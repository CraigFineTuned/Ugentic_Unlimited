"""
Check Process List
Running processes by resource usage
"""

import psutil
from typing import Dict, Any


def check_process_list(server_name: str = "localhost", top_n: int = 10) -> Dict[str, Any]:
    """
    Gets list of running processes sorted by resource usage.

    Args:
        server_name: Server identifier
        top_n: Number of top processes to return

    Returns:
        Dict with process list and high CPU count
    """
    try:
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append({
                    "pid": proc.info['pid'],
                    "name": proc.info['name'],
                    "cpu_percent": proc.info['cpu_percent'],
                    "memory_percent": round(proc.info['memory_percent'], 2)
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        # Sort by CPU usage
        processes.sort(key=lambda x: x['cpu_percent'] or 0, reverse=True)

        return {
            "server": server_name,
            "total_processes": len(processes),
            "top_processes": processes[:top_n],
            "high_cpu_count": len([p for p in processes if (p['cpu_percent'] or 0) > 50])
        }
    except Exception as e:
        return {
            "server": server_name,
            "error": str(e)
        }
