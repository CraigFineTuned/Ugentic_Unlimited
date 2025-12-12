"""
Code Validator - Security Layer for Agent-Generated Code
Validates Python code using AST analysis before execution

Phase 2: Code Execution Migration
"""

import ast
from typing import Dict, Any, List, Set
from dataclasses import dataclass


@dataclass
class ValidationResult:
    """Result of code validation"""
    valid: bool
    error: str = None
    warnings: List[str] = None

    def __post_init__(self):
        if self.warnings is None:
            self.warnings = []


class CodeValidator:
    """
    Validates agent-generated Python code for security issues.
    Uses AST (Abstract Syntax Tree) analysis to detect dangerous patterns.

    Security Layers:
    1. Syntax validation (is it valid Python?)
    2. Import validation (no dangerous modules)
    3. Function call validation (no dangerous builtins)
    4. Size validation (code not too large)
    """

    # Modules that are completely banned
    BANNED_MODULES: Set[str] = {
        # System access
        'os',
        'sys',
        'subprocess',
        'shutil',
        'pathlib',  # Can be used for file manipulation

        # Code execution
        'eval',
        'exec',
        'compile',
        'code',
        'codeop',

        # Network access (sandbox has no network anyway, but defense in depth)
        'socket',
        'urllib',
        'urllib2',
        'urllib3',
        'httplib',
        'ftplib',
        'smtplib',
        'telnetlib',
        'asyncio',  # Can be used for network

        # Process/threading (resource exhaustion)
        'multiprocessing',
        'threading',
        'concurrent',
        '_thread',

        # Dangerous introspection
        'inspect',
        'ctypes',
        'gc',

        # File operations
        'io',
        'tempfile',
        'glob',
        'fnmatch',

        # Pickle (arbitrary code execution)
        'pickle',
        'cPickle',
        'shelve',
        'marshal',
    }

    # Specific imports that are banned (module.attribute)
    BANNED_IMPORTS: Set[str] = {
        'os.system',
        'os.popen',
        'os.spawn',
        'os.exec',
        'os.fork',
        'os.kill',
        'os.remove',
        'os.unlink',
        'os.rmdir',
        'os.makedirs',
        'os.rename',
        'commands.getoutput',
        'commands.getstatusoutput',
        'pty.spawn',
    }

    # Dangerous builtin functions
    BANNED_BUILTINS: Set[str] = {
        'eval',
        'exec',
        'compile',
        '__import__',
        'open',  # File access
        'input',  # User input in sandbox
        'breakpoint',
        'help',  # Can leak info
        'vars',
        'dir',
        'globals',
        'locals',
        'getattr',
        'setattr',
        'delattr',
        'hasattr',
    }

    # Maximum code size (10KB)
    MAX_CODE_SIZE: int = 10240

    # Maximum AST depth (prevent deeply nested code)
    MAX_AST_DEPTH: int = 50

    def __init__(self, strict_mode: bool = True):
        """
        Initialize code validator.

        Args:
            strict_mode: If True, applies maximum restrictions.
                        If False, allows some normally banned operations.
        """
        self.strict_mode = strict_mode

    def validate(self, code: str) -> ValidationResult:
        """
        Validate Python code for security issues.

        Args:
            code: Python source code to validate

        Returns:
            ValidationResult with valid status and any errors/warnings
        """
        warnings = []

        # Layer 1: Size check
        if len(code) > self.MAX_CODE_SIZE:
            return ValidationResult(
                valid=False,
                error=f"Code exceeds maximum size ({len(code)} > {self.MAX_CODE_SIZE} bytes)"
            )

        # Layer 2: Syntax validation
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            return ValidationResult(
                valid=False,
                error=f"Syntax error at line {e.lineno}: {e.msg}"
            )

        # Layer 3: AST depth check
        depth = self._get_ast_depth(tree)
        if depth > self.MAX_AST_DEPTH:
            return ValidationResult(
                valid=False,
                error=f"Code too deeply nested (depth {depth} > {self.MAX_AST_DEPTH})"
            )

        # Layer 4: Import validation
        import_result = self._validate_imports(tree)
        if not import_result.valid:
            return import_result
        warnings.extend(import_result.warnings)

        # Layer 5: Dangerous function call validation
        call_result = self._validate_calls(tree)
        if not call_result.valid:
            return call_result
        warnings.extend(call_result.warnings)

        # Layer 6: Dangerous attribute access
        attr_result = self._validate_attributes(tree)
        if not attr_result.valid:
            return attr_result
        warnings.extend(attr_result.warnings)

        return ValidationResult(valid=True, warnings=warnings)

    def _get_ast_depth(self, node: ast.AST, current_depth: int = 0) -> int:
        """Calculate maximum depth of AST tree"""
        max_depth = current_depth
        for child in ast.iter_child_nodes(node):
            child_depth = self._get_ast_depth(child, current_depth + 1)
            max_depth = max(max_depth, child_depth)
        return max_depth

    def _validate_imports(self, tree: ast.AST) -> ValidationResult:
        """Check for banned imports"""
        warnings = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    module_name = alias.name.split('.')[0]
                    if module_name in self.BANNED_MODULES:
                        return ValidationResult(
                            valid=False,
                            error=f"Banned import: '{alias.name}' (security restriction)"
                        )
                    if alias.name in self.BANNED_IMPORTS:
                        return ValidationResult(
                            valid=False,
                            error=f"Banned import: '{alias.name}' (security restriction)"
                        )

            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    module_name = node.module.split('.')[0]
                    if module_name in self.BANNED_MODULES:
                        return ValidationResult(
                            valid=False,
                            error=f"Banned import: 'from {node.module}' (security restriction)"
                        )

                    # Check specific imports
                    for alias in node.names:
                        full_import = f"{node.module}.{alias.name}"
                        if full_import in self.BANNED_IMPORTS:
                            return ValidationResult(
                                valid=False,
                                error=f"Banned import: '{full_import}' (security restriction)"
                            )

        return ValidationResult(valid=True, warnings=warnings)

    def _validate_calls(self, tree: ast.AST) -> ValidationResult:
        """Check for banned function calls"""
        warnings = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                # Check direct function calls like eval(), exec()
                if isinstance(node.func, ast.Name):
                    if node.func.id in self.BANNED_BUILTINS:
                        return ValidationResult(
                            valid=False,
                            error=f"Banned function call: '{node.func.id}()' (security restriction)"
                        )

                # Check method calls like os.system()
                elif isinstance(node.func, ast.Attribute):
                    if node.func.attr in {'system', 'popen', 'spawn', 'exec', 'eval'}:
                        return ValidationResult(
                            valid=False,
                            error=f"Banned method call: '.{node.func.attr}()' (security restriction)"
                        )

        return ValidationResult(valid=True, warnings=warnings)

    def _validate_attributes(self, tree: ast.AST) -> ValidationResult:
        """Check for dangerous attribute access patterns"""
        warnings = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute):
                # Check for dunder access (potential sandbox escape)
                if node.attr.startswith('__') and node.attr.endswith('__'):
                    if node.attr not in {'__init__', '__str__', '__repr__', '__len__', '__iter__'}:
                        return ValidationResult(
                            valid=False,
                            error=f"Banned attribute access: '{node.attr}' (potential sandbox escape)"
                        )

                # Check for _private attribute access in strict mode
                if self.strict_mode and node.attr.startswith('_') and not node.attr.startswith('__'):
                    warnings.append(f"Accessing private attribute: '{node.attr}'")

        return ValidationResult(valid=True, warnings=warnings)

    def prepare_code(self, code: str) -> str:
        """
        Prepare code for safe execution by wrapping with error handling.

        Args:
            code: Validated Python code

        Returns:
            Code wrapped with safety measures
        """
        # Add timeout and output capture
        wrapped = f'''
import sys
import traceback

# Capture output
_output = []
_original_print = print

def _safe_print(*args, **kwargs):
    _output.append(' '.join(str(a) for a in args))
    _original_print(*args, **kwargs)

print = _safe_print

try:
{self._indent(code, 4)}
except Exception as _e:
    print(f"ERROR: {{type(_e).__name__}}: {{str(_e)}}")
    traceback.print_exc()
    sys.exit(1)
'''
        return wrapped

    def _indent(self, code: str, spaces: int) -> str:
        """Add indentation to code block"""
        indent = ' ' * spaces
        return '\n'.join(indent + line for line in code.split('\n'))


# Convenience function for quick validation
def validate_code(code: str, strict: bool = True) -> ValidationResult:
    """
    Quick validation of Python code.

    Args:
        code: Python source code
        strict: Use strict security mode

    Returns:
        ValidationResult
    """
    validator = CodeValidator(strict_mode=strict)
    return validator.validate(code)
