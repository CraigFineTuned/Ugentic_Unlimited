"""
Check Disk Space
Disk usage across all mounted drives
"""

import psutil
from typing import Dict, Any


def check_disk_space(server_name: str = "localhost") -> Dict[str, Any]:
    """
    Checks disk space on all mounted drives.
    Returns usage percentages and critical alerts.

    Args:
        server_name: Server identifier

    Returns:
        Dict with disk info for all partitions
    """
    try:
        partitions = psutil.disk_partitions()
        disk_info = []

        for partition in partitions:
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                disk_info.append({
                    "device": partition.device,
                    "mountpoint": partition.mountpoint,
                    "total_gb": round(usage.total / (1024**3), 2),
                    "used_gb": round(usage.used / (1024**3), 2),
                    "free_gb": round(usage.free / (1024**3), 2),
                    "percent": round(usage.percent, 2),
                    "status": "critical" if usage.percent > 90 else "warning" if usage.percent > 80 else "normal"
                })
            except PermissionError:
                continue

        return {
            "server": server_name,
            "disks": disk_info,
            "critical_disks": [d for d in disk_info if d["status"] == "critical"]
        }
    except Exception as e:
        return {
            "server": server_name,
            "error": str(e)
        }
