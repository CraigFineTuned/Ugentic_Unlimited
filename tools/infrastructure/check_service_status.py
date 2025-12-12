"""
Check Service Status
Service state and uptime monitoring
"""

import random
from typing import Dict, Any


def check_service_status(server_name: str = "localhost", service_name: str = "unknown") -> Dict[str, Any]:
    """
    Checks if specific service is running.
    Returns service state and uptime.

    Args:
        server_name: Server identifier
        service_name: Name of the service to check

    Returns:
        Dict with running status, uptime, restart count
    """
    # Check if service process exists (simplified)
    running_services = {
        "apache": True,
        "mysql": True,
        "nginx": True,
        "docker": True,
        "postgresql": False,  # Simulate stopped service
    }

    is_running = running_services.get(service_name.lower(), True)

    return {
        "server": server_name,
        "service": service_name,
        "running": is_running,
        "status": "active" if is_running else "stopped",
        "uptime_hours": random.randint(1, 720) if is_running else 0,
        "restarts_today": random.randint(0, 3)
    }
