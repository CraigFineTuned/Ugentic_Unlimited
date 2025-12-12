"""
Get System Uptime
System uptime since boot
"""

import psutil
from datetime import datetime
from typing import Dict, Any


def get_system_uptime(server_name: str = "localhost") -> Dict[str, Any]:
    """
    Gets system uptime since last boot.

    Args:
        server_name: Server identifier

    Returns:
        Dict with boot time and uptime breakdown
    """
    try:
        boot_time = datetime.fromtimestamp(psutil.boot_time())
        uptime = datetime.now() - boot_time

        return {
            "server": server_name,
            "boot_time": boot_time.isoformat(),
            "uptime_days": uptime.days,
            "uptime_hours": uptime.seconds // 3600,
            "uptime_minutes": (uptime.seconds % 3600) // 60
        }
    except Exception as e:
        return {
            "server": server_name,
            "error": str(e)
        }
