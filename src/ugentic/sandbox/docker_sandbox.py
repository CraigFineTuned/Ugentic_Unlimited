"""
Docker Sandbox - Secure Code Execution Environment
Executes agent-generated Python code in isolated Docker containers

Phase 2: Code Execution Migration
"""

import docker
import tempfile
import os
import time
import logging
from typing import Dict, Any, Optional
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger(__name__)


@dataclass
class ExecutionResult:
    """Result of code execution in sandbox"""
    success: bool
    stdout: str
    stderr: str
    exit_code: int
    execution_time_ms: float
    error: str = None
    timed_out: bool = False
    resource_exceeded: bool = False


class DockerSandbox:
    """
    Secure code execution environment using Docker containers.

    Security Features:
    - Isolated filesystem (only /tools mounted read-only)
    - No network access
    - Resource limits (CPU, memory, processes)
    - Execution timeout
    - Non-root user inside container

    Usage:
        sandbox = DockerSandbox()
        result = sandbox.execute("print('Hello, World!')")
        print(result.stdout)
    """

    # Default resource limits
    DEFAULT_MEMORY_LIMIT = '256m'  # 256MB RAM
    DEFAULT_CPU_QUOTA = 50000      # 50% of 1 CPU
    DEFAULT_PIDS_LIMIT = 50        # Max 50 processes
    DEFAULT_TIMEOUT = 30           # 30 seconds

    # Docker image name
    IMAGE_NAME = 'ugentic-sandbox'
    IMAGE_TAG = 'latest'

    def __init__(
        self,
        memory_limit: str = DEFAULT_MEMORY_LIMIT,
        cpu_quota: int = DEFAULT_CPU_QUOTA,
        pids_limit: int = DEFAULT_PIDS_LIMIT,
        timeout: int = DEFAULT_TIMEOUT,
        tools_dir: str = None
    ):
        """
        Initialize Docker sandbox.

        Args:
            memory_limit: Container memory limit (e.g., '256m', '512m')
            cpu_quota: CPU quota (50000 = 50% of 1 CPU)
            pids_limit: Maximum number of processes
            timeout: Execution timeout in seconds
            tools_dir: Path to tools directory (mounted read-only)
        """
        self.memory_limit = memory_limit
        self.cpu_quota = cpu_quota
        self.pids_limit = pids_limit
        self.timeout = timeout

        # Find tools directory
        if tools_dir:
            self.tools_dir = Path(tools_dir).resolve()
        else:
            # Default: relative to project root
            self.tools_dir = Path(__file__).parent.parent.parent.parent / 'tools'

        # Initialize Docker client
        try:
            self.client = docker.from_env()
            self._verify_docker()
        except docker.errors.DockerException as e:
            logger.error(f"Failed to connect to Docker: {e}")
            raise RuntimeError(
                "Docker is not running or not accessible. "
                "Please start Docker Desktop and try again."
            ) from e

    def _verify_docker(self):
        """Verify Docker is running and accessible"""
        try:
            self.client.ping()
            logger.info("Docker connection verified")
        except docker.errors.APIError as e:
            raise RuntimeError(f"Docker API error: {e}")

    def build_image(self, force_rebuild: bool = False) -> bool:
        """
        Build the sandbox Docker image.

        Args:
            force_rebuild: Force rebuild even if image exists

        Returns:
            True if build successful
        """
        image_full_name = f"{self.IMAGE_NAME}:{self.IMAGE_TAG}"

        # Check if image already exists
        if not force_rebuild:
            try:
                self.client.images.get(image_full_name)
                logger.info(f"Image {image_full_name} already exists")
                return True
            except docker.errors.ImageNotFound:
                pass

        # Find Dockerfile
        dockerfile_dir = Path(__file__).parent.parent.parent.parent / 'docker'
        dockerfile_path = dockerfile_dir / 'Dockerfile'

        if not dockerfile_path.exists():
            raise FileNotFoundError(f"Dockerfile not found at {dockerfile_path}")

        logger.info(f"Building image {image_full_name}...")

        try:
            # Build image
            image, build_logs = self.client.images.build(
                path=str(dockerfile_dir.parent),  # Context is project root
                dockerfile=str(dockerfile_path),
                tag=image_full_name,
                rm=True,  # Remove intermediate containers
                forcerm=True,  # Always remove intermediate containers
            )

            # Log build output
            for log in build_logs:
                if 'stream' in log:
                    logger.debug(log['stream'].strip())

            logger.info(f"Successfully built image {image_full_name}")
            return True

        except docker.errors.BuildError as e:
            logger.error(f"Failed to build image: {e}")
            raise

    def execute(
        self,
        code: str,
        timeout: int = None,
        environment: Dict[str, str] = None
    ) -> ExecutionResult:
        """
        Execute Python code in isolated container.

        Args:
            code: Python code to execute
            timeout: Override default timeout (seconds)
            environment: Additional environment variables

        Returns:
            ExecutionResult with stdout, stderr, exit code
        """
        timeout = timeout or self.timeout
        start_time = time.time()

        # Create temporary file with code
        temp_file = None
        container = None

        try:
            # Write code to temporary file
            temp_file = tempfile.NamedTemporaryFile(
                mode='w',
                suffix='.py',
                delete=False,
                encoding='utf-8'
            )
            temp_file.write(code)
            temp_file.close()

            # Prepare volumes
            volumes = {
                temp_file.name: {
                    'bind': '/code/script.py',
                    'mode': 'ro'
                }
            }

            # Mount tools directory if it exists
            if self.tools_dir.exists():
                volumes[str(self.tools_dir)] = {
                    'bind': '/tools',
                    'mode': 'ro'
                }

            # Prepare environment
            env = {'PYTHONPATH': '/tools'}
            if environment:
                env.update(environment)

            # Run container
            container = self.client.containers.run(
                f"{self.IMAGE_NAME}:{self.IMAGE_TAG}",
                command=['python', '/code/script.py'],
                volumes=volumes,
                environment=env,
                mem_limit=self.memory_limit,
                cpu_quota=self.cpu_quota,
                pids_limit=self.pids_limit,
                network_mode='none',  # No network access
                detach=True,
                remove=False,  # We'll remove after getting logs
                user='sandbox',
                working_dir='/code',
                read_only=False,  # /code needs to be writable for Python
            )

            # Wait for completion with timeout
            try:
                exit_result = container.wait(timeout=timeout)
                exit_code = exit_result.get('StatusCode', -1)
                timed_out = False
            except Exception as e:
                # Timeout or other error
                logger.warning(f"Container execution issue: {e}")
                container.kill()
                exit_code = -1
                timed_out = True

            # Get logs
            stdout = container.logs(stdout=True, stderr=False).decode('utf-8')
            stderr = container.logs(stdout=False, stderr=True).decode('utf-8')

            execution_time = (time.time() - start_time) * 1000

            # Check for resource limit errors in stderr
            resource_exceeded = 'MemoryError' in stderr or 'killed' in stderr.lower()

            return ExecutionResult(
                success=exit_code == 0 and not timed_out,
                stdout=stdout,
                stderr=stderr,
                exit_code=exit_code,
                execution_time_ms=execution_time,
                timed_out=timed_out,
                resource_exceeded=resource_exceeded,
                error=stderr if exit_code != 0 else None
            )

        except docker.errors.ContainerError as e:
            execution_time = (time.time() - start_time) * 1000
            return ExecutionResult(
                success=False,
                stdout='',
                stderr=str(e),
                exit_code=e.exit_status,
                execution_time_ms=execution_time,
                error=f"Container error: {str(e)}"
            )

        except docker.errors.ImageNotFound:
            return ExecutionResult(
                success=False,
                stdout='',
                stderr='Sandbox image not found. Run build_image() first.',
                exit_code=-1,
                execution_time_ms=0,
                error="Image not found. Please build the sandbox image first."
            )

        except Exception as e:
            execution_time = (time.time() - start_time) * 1000
            logger.error(f"Execution error: {e}")
            return ExecutionResult(
                success=False,
                stdout='',
                stderr=str(e),
                exit_code=-1,
                execution_time_ms=execution_time,
                error=f"Execution error: {str(e)}"
            )

        finally:
            # Cleanup temporary file
            if temp_file and os.path.exists(temp_file.name):
                try:
                    os.unlink(temp_file.name)
                except:
                    pass

            # Cleanup container
            if container:
                try:
                    container.remove(force=True)
                except:
                    pass

    def health_check(self) -> Dict[str, Any]:
        """
        Check sandbox health and readiness.

        Returns:
            Dict with health status information
        """
        health = {
            'docker_running': False,
            'image_available': False,
            'tools_mounted': False,
            'can_execute': False,
            'errors': []
        }

        # Check Docker
        try:
            self.client.ping()
            health['docker_running'] = True
        except Exception as e:
            health['errors'].append(f"Docker not running: {e}")
            return health

        # Check image
        try:
            self.client.images.get(f"{self.IMAGE_NAME}:{self.IMAGE_TAG}")
            health['image_available'] = True
        except docker.errors.ImageNotFound:
            health['errors'].append("Sandbox image not found. Run build_image() first.")

        # Check tools directory
        if self.tools_dir.exists():
            health['tools_mounted'] = True
        else:
            health['errors'].append(f"Tools directory not found: {self.tools_dir}")

        # Try a simple execution
        if health['image_available']:
            result = self.execute("print('health_check_ok')", timeout=10)
            if result.success and 'health_check_ok' in result.stdout:
                health['can_execute'] = True
            else:
                health['errors'].append(f"Execution test failed: {result.error or result.stderr}")

        return health

    def cleanup(self):
        """Clean up any orphaned containers from this sandbox"""
        try:
            containers = self.client.containers.list(
                all=True,
                filters={'ancestor': f"{self.IMAGE_NAME}:{self.IMAGE_TAG}"}
            )
            for container in containers:
                try:
                    container.remove(force=True)
                    logger.info(f"Cleaned up orphaned container: {container.short_id}")
                except:
                    pass
        except Exception as e:
            logger.warning(f"Cleanup error: {e}")


# Convenience function for quick execution
def execute_code(code: str, timeout: int = 30) -> ExecutionResult:
    """
    Quick code execution in sandbox.

    Args:
        code: Python code to execute
        timeout: Execution timeout in seconds

    Returns:
        ExecutionResult
    """
    sandbox = DockerSandbox(timeout=timeout)
    return sandbox.execute(code)
