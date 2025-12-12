"""
Check Server Metrics
Real-time CPU, memory, disk monitoring
"""

import psutil
from datetime import datetime
from typing import Dict, Any


def check_server_metrics(server_name: str = "localhost") -> Dict[str, Any]:
    """
    Checks actual server CPU, memory, disk usage.
    Returns real-time performance data with status classification.

    Args:
        server_name: Server identifier (default: localhost)

    Returns:
        Dict with cpu_percent, memory_percent, disk_percent, status
    """
    try:
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')

        # Classify status
        status = "normal"
        if cpu_percent > 80 or memory.percent > 85:
            status = "critical"
        elif cpu_percent > 60 or memory.percent > 70:
            status = "degraded"

        return {
            "server": server_name,
            "timestamp": datetime.now().isoformat(),
            "cpu_percent": round(cpu_percent, 2),
            "memory_percent": round(memory.percent, 2),
            "memory_available_gb": round(memory.available / (1024**3), 2),
            "memory_total_gb": round(memory.total / (1024**3), 2),
            "disk_percent": round(disk.percent, 2),
            "disk_free_gb": round(disk.free / (1024**3), 2),
            "status": status
        }
    except Exception as e:
        return {
            "server": server_name,
            "error": str(e),
            "status": "unknown"
        }
