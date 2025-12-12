"""
Code Execution Tool
Enables agents to execute generated Python code in the secure sandbox

Phase 2: Code Execution Migration

This tool provides agents with the ability to:
1. Search for available tools using the ToolDiscovery system
2. Generate and execute Python code in the Docker sandbox
3. Get filtered results back for analysis

Usage in ReAct Engine:
    Agent can use these tools:
    - search_tools: Find relevant tools for a task
    - execute_code: Run Python code in sandbox
"""

import json
from typing import Dict, Any, List
from ..sandbox.executor import SandboxExecutor
from ..sandbox.code_validator import CodeValidator

# Import tool discovery (from new tools/ directory)
import sys
from pathlib import Path
tools_path = Path(__file__).parent.parent.parent.parent / 'tools'
sys.path.insert(0, str(tools_path))
from _utils.search_tools import ToolDiscovery


class CodeExecutionTool:
    """
    Tool for executing agent-generated Python code in a secure sandbox.

    This replaces direct tool calls with a more flexible code execution model:
    - Agent writes Python code that uses available tools
    - Code is validated for security
    - Code runs in isolated Docker container
    - Results are returned to agent for analysis

    Security:
    - All code passes through CodeValidator (AST analysis)
    - Execution happens in isolated Docker container
    - No network access, resource limits enforced
    - Dangerous imports blocked
    """

    def __init__(self, auto_build: bool = True):
        """
        Initialize code execution tool.

        Args:
            auto_build: Automatically build Docker image if missing
        """
        self.executor = SandboxExecutor(
            strict_validation=True,
            timeout=30,
            memory_limit='256m',
            auto_build_image=auto_build
        )
        self.discovery = ToolDiscovery()
        self._execution_count = 0
        self._last_result = None

    def search_tools(self, query: str, domain: str = None, limit: int = 5) -> Dict[str, Any]:
        """
        Search for available tools matching a query.

        This is the entry point for agents to discover what tools are available
        before generating code.

        Args:
            query: Search keywords (e.g., "disk space", "user permissions")
            domain: Optional domain filter (infrastructure, network, etc.)
            limit: Maximum results to return

        Returns:
            Dict with matching tools and their usage information
        """
        results = self.discovery.search(query, domain, limit)

        if not results:
            return {
                "success": True,
                "tools_found": 0,
                "message": f"No tools found for query: '{query}'",
                "suggestion": "Try broader keywords or check available domains"
            }

        # Format for agent consumption
        tools_info = []
        for tool in results:
            tools_info.append({
                "name": tool['name'],
                "domain": tool['domain'],
                "description": tool['description'],
                "import_statement": tool['import_statement'],
                "parameters": tool.get('parameters', {}),
                "example": tool.get('example', f"{tool['name']}()")
            })

        return {
            "success": True,
            "tools_found": len(tools_info),
            "tools": tools_info,
            "usage_hint": "Import the tool and call it with appropriate parameters"
        }

    def list_domains(self) -> Dict[str, Any]:
        """
        List all available tool domains.

        Returns:
            Dict with domain names and tool counts
        """
        domains = self.discovery.list_all_domains()
        counts = self.discovery.get_tool_count()

        return {
            "success": True,
            "domains": domains,
            "tool_counts": counts,
            "total_tools": sum(counts.values())
        }

    def execute_code(self, code: str, timeout: int = 30) -> Dict[str, Any]:
        """
        Execute Python code in the secure sandbox.

        The code should:
        1. Import required tools using the filesystem path
        2. Call tools with appropriate parameters
        3. Print results for the agent to analyze

        Args:
            code: Python source code to execute
            timeout: Execution timeout in seconds

        Returns:
            Dict with execution results, stdout, stderr, and status

        Example code:
            from infrastructure.check_disk_space import check_disk_space
            result = check_disk_space()
            if result['disks']:
                for disk in result['disks']:
                    if disk['percent'] > 80:
                        print(f"WARNING: {disk['mountpoint']} is {disk['percent']}% full")
        """
        self._execution_count += 1

        # Execute in sandbox
        result = self.executor.execute(code, timeout=timeout)

        # Store for debugging
        self._last_result = result

        # Format response
        response = {
            "success": result.success,
            "validated": result.validated,
            "executed": result.executed,
            "execution_id": self._execution_count
        }

        if result.success:
            response["output"] = result.stdout.strip()
            response["execution_time_ms"] = result.execution_time_ms
        else:
            response["error"] = result.validation_error or result.execution_error
            response["stderr"] = result.stderr if result.stderr else None

        if result.warnings:
            response["warnings"] = result.warnings

        return response

    def validate_code(self, code: str) -> Dict[str, Any]:
        """
        Validate code without executing it.

        Useful for checking if generated code is safe before execution.

        Args:
            code: Python source code to validate

        Returns:
            Dict with validation result
        """
        result = self.executor.validate_only(code)

        return {
            "valid": result.valid,
            "error": result.error,
            "warnings": result.warnings
        }

    def get_tool_info(self, tool_name: str, domain: str) -> Dict[str, Any]:
        """
        Get detailed information about a specific tool.

        Args:
            tool_name: Name of the tool
            domain: Domain containing the tool

        Returns:
            Dict with tool details and usage example
        """
        tool = self.discovery.get_tool(tool_name, domain)

        if not tool:
            return {
                "success": False,
                "error": f"Tool '{tool_name}' not found in domain '{domain}'"
            }

        # Generate usage example
        params = tool.get('parameters', {})
        param_example = ", ".join(
            f"{k}={repr(v.get('default', '...'))} " if not v.get('required') else f"{k}=..."
            for k, v in params.items()
        )

        return {
            "success": True,
            "name": tool['name'],
            "domain": tool['domain'],
            "description": tool['description'],
            "import_statement": tool['import_statement'],
            "parameters": params,
            "usage_example": f"{tool['name']}({param_example})"
        }

    def health_check(self) -> Dict[str, Any]:
        """
        Check if code execution system is healthy.

        Returns:
            Dict with health status
        """
        executor_health = self.executor.health_check()

        return {
            "executor_ready": executor_health.get('ready', False),
            "docker_running": executor_health.get('sandbox_health', {}).get('docker_running', False),
            "image_available": executor_health.get('sandbox_health', {}).get('image_available', False),
            "tools_available": len(self.discovery.list_all_domains()) > 0,
            "total_tools": sum(self.discovery.get_tool_count().values()),
            "executions_this_session": self._execution_count
        }


# Tool registry integration functions
def get_code_execution_tools() -> List[Dict[str, Any]]:
    """
    Get tool definitions for ToolRegistry integration.

    Returns:
        List of tool definitions compatible with ToolRegistry
    """
    tool = CodeExecutionTool(auto_build=False)  # Don't auto-build on import

    return [
        {
            "name": "search_tools",
            "description": "Search for available diagnostic tools by keyword. Use this to find tools before writing code.",
            "function": tool.search_tools,
            "parameters": {
                "query": {"type": "str", "required": True, "description": "Search keywords"},
                "domain": {"type": "str", "required": False, "description": "Filter by domain"},
                "limit": {"type": "int", "required": False, "default": 5}
            }
        },
        {
            "name": "execute_code",
            "description": "Execute Python code in secure sandbox. Import tools from tools/{domain}/{tool}.py and call them.",
            "function": tool.execute_code,
            "parameters": {
                "code": {"type": "str", "required": True, "description": "Python code to execute"},
                "timeout": {"type": "int", "required": False, "default": 30}
            }
        },
        {
            "name": "list_tool_domains",
            "description": "List all available tool domains (infrastructure, network, etc.)",
            "function": tool.list_domains,
            "parameters": {}
        },
        {
            "name": "validate_code",
            "description": "Check if code is safe to execute without running it",
            "function": tool.validate_code,
            "parameters": {
                "code": {"type": "str", "required": True}
            }
        }
    ]


# Singleton instance for easy access
_code_tool_instance = None


def get_code_tool() -> CodeExecutionTool:
    """Get singleton CodeExecutionTool instance"""
    global _code_tool_instance
    if _code_tool_instance is None:
        _code_tool_instance = CodeExecutionTool()
    return _code_tool_instance


# =============================================================================
# WRAPPER FUNCTIONS FOR TOOL REGISTRY INTEGRATION
# These functions match the existing tool pattern for easy registration
# =============================================================================

def search_tools(query: str, domain: str = None, limit: int = 5) -> Dict[str, Any]:
    """
    Search for available diagnostic tools by keyword.

    Use this to discover what tools are available before generating code.

    Args:
        query: Search keywords (e.g., "disk space", "user permissions")
        domain: Optional domain filter (infrastructure, network, application, support, manager)
        limit: Maximum results to return (default 5)

    Returns:
        Dict with matching tools and their usage information
    """
    return get_code_tool().search_tools(query, domain, limit)


def execute_code(code: str, timeout: int = 30) -> Dict[str, Any]:
    """
    Execute Python code in a secure Docker sandbox.

    The code should import tools from the tools directory and call them.
    All code is validated for security before execution.

    Args:
        code: Python source code to execute
        timeout: Execution timeout in seconds (default 30)

    Returns:
        Dict with execution results including output, success status, and timing

    Example code:
        from infrastructure.check_disk_space import check_disk_space
        result = check_disk_space()
        for disk in result.get('disks', []):
            if disk['percent'] > 80:
                print(f"WARNING: {disk['mountpoint']} is {disk['percent']}% full")
    """
    return get_code_tool().execute_code(code, timeout)


def list_tool_domains() -> Dict[str, Any]:
    """
    List all available tool domains.

    Returns:
        Dict with domain names and tool counts
    """
    return get_code_tool().list_domains()


def validate_code(code: str) -> Dict[str, Any]:
    """
    Validate code for safety without executing it.

    Checks for dangerous imports (os, subprocess, etc.) and other security issues.

    Args:
        code: Python source code to validate

    Returns:
        Dict with validation result (valid: bool, error: str, warnings: list)
    """
    return get_code_tool().validate_code(code)


def get_tool_info(tool_name: str, domain: str) -> Dict[str, Any]:
    """
    Get detailed information about a specific tool.

    Args:
        tool_name: Name of the tool (e.g., "check_disk_space")
        domain: Domain containing the tool (e.g., "infrastructure")

    Returns:
        Dict with tool details, parameters, and usage example
    """
    return get_code_tool().get_tool_info(tool_name, domain)
