"""
Sandbox Executor - High-level interface for safe code execution
Combines validation and execution in a single workflow

Phase 2: Code Execution Migration
"""

import logging
from typing import Dict, Any, Optional
from dataclasses import dataclass

from .code_validator import CodeValidator, ValidationResult
from .docker_sandbox import DockerSandbox, ExecutionResult

logger = logging.getLogger(__name__)


@dataclass
class SafeExecutionResult:
    """Combined result of validation and execution"""
    success: bool
    validated: bool
    executed: bool
    stdout: str
    stderr: str
    exit_code: int
    execution_time_ms: float
    validation_error: str = None
    execution_error: str = None
    warnings: list = None

    def __post_init__(self):
        if self.warnings is None:
            self.warnings = []


class SandboxExecutor:
    """
    High-level executor that combines code validation with sandboxed execution.

    This is the primary interface for agent code execution:
    1. Validates code for security issues
    2. Prepares code with safety wrappers
    3. Executes in Docker sandbox
    4. Returns combined results

    Usage:
        executor = SandboxExecutor()
        result = executor.execute('''
            from tools.infrastructure.check_disk_space import check_disk_space
            result = check_disk_space()
            print(f"Disk usage: {result['disk_percent']}%")
        ''')

        if result.success:
            print(result.stdout)
        else:
            print(f"Error: {result.execution_error or result.validation_error}")
    """

    def __init__(
        self,
        strict_validation: bool = True,
        timeout: int = 30,
        memory_limit: str = '256m',
        auto_build_image: bool = True
    ):
        """
        Initialize sandbox executor.

        Args:
            strict_validation: Use strict security validation
            timeout: Default execution timeout in seconds
            memory_limit: Container memory limit
            auto_build_image: Automatically build Docker image if missing
        """
        self.validator = CodeValidator(strict_mode=strict_validation)
        self.sandbox = DockerSandbox(
            timeout=timeout,
            memory_limit=memory_limit
        )
        self.auto_build_image = auto_build_image
        self._image_built = False

    def _ensure_image(self):
        """Ensure Docker image is available"""
        if self._image_built:
            return

        try:
            health = self.sandbox.health_check()
            if not health['image_available'] and self.auto_build_image:
                logger.info("Building sandbox Docker image...")
                self.sandbox.build_image()
            self._image_built = True
        except Exception as e:
            logger.error(f"Failed to ensure Docker image: {e}")
            raise

    def execute(
        self,
        code: str,
        timeout: int = None,
        skip_validation: bool = False
    ) -> SafeExecutionResult:
        """
        Validate and execute Python code safely.

        Args:
            code: Python source code to execute
            timeout: Override default timeout
            skip_validation: Skip security validation (NOT RECOMMENDED)

        Returns:
            SafeExecutionResult with combined validation and execution results
        """
        # Step 1: Validate code
        if not skip_validation:
            validation = self.validator.validate(code)

            if not validation.valid:
                return SafeExecutionResult(
                    success=False,
                    validated=False,
                    executed=False,
                    stdout='',
                    stderr='',
                    exit_code=-1,
                    execution_time_ms=0,
                    validation_error=validation.error,
                    warnings=validation.warnings
                )

            warnings = validation.warnings
        else:
            warnings = ['Validation skipped - security not guaranteed']

        # Step 2: Ensure Docker image exists
        try:
            self._ensure_image()
        except Exception as e:
            return SafeExecutionResult(
                success=False,
                validated=True,
                executed=False,
                stdout='',
                stderr=str(e),
                exit_code=-1,
                execution_time_ms=0,
                execution_error=f"Docker setup failed: {e}",
                warnings=warnings
            )

        # Step 3: Prepare code with safety wrappers
        prepared_code = self.validator.prepare_code(code)

        # Step 4: Execute in sandbox
        try:
            result = self.sandbox.execute(prepared_code, timeout=timeout)

            return SafeExecutionResult(
                success=result.success,
                validated=True,
                executed=True,
                stdout=result.stdout,
                stderr=result.stderr,
                exit_code=result.exit_code,
                execution_time_ms=result.execution_time_ms,
                execution_error=result.error if not result.success else None,
                warnings=warnings
            )

        except Exception as e:
            logger.error(f"Execution failed: {e}")
            return SafeExecutionResult(
                success=False,
                validated=True,
                executed=False,
                stdout='',
                stderr=str(e),
                exit_code=-1,
                execution_time_ms=0,
                execution_error=f"Execution failed: {e}",
                warnings=warnings
            )

    def validate_only(self, code: str) -> ValidationResult:
        """
        Only validate code without executing.

        Args:
            code: Python source code

        Returns:
            ValidationResult
        """
        return self.validator.validate(code)

    def health_check(self) -> Dict[str, Any]:
        """
        Check executor health and readiness.

        Returns:
            Dict with health status
        """
        health = {
            'validator_ready': True,
            'sandbox_health': None,
            'ready': False
        }

        try:
            health['sandbox_health'] = self.sandbox.health_check()
            health['ready'] = (
                health['sandbox_health']['docker_running'] and
                health['sandbox_health']['image_available']
            )
        except Exception as e:
            health['sandbox_health'] = {'error': str(e)}

        return health

    def build_sandbox_image(self, force: bool = False) -> bool:
        """
        Build the sandbox Docker image.

        Args:
            force: Force rebuild even if image exists

        Returns:
            True if successful
        """
        return self.sandbox.build_image(force_rebuild=force)


# Convenience function
def safe_execute(code: str, timeout: int = 30) -> SafeExecutionResult:
    """
    Quick safe execution of Python code.

    Args:
        code: Python source code
        timeout: Execution timeout in seconds

    Returns:
        SafeExecutionResult
    """
    executor = SandboxExecutor(timeout=timeout)
    return executor.execute(code)
