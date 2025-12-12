"""
Check Client Metrics
Client machine metrics collection
"""

import random
from typing import Dict, Any


def check_client_metrics(user_id: str) -> Dict[str, Any]:
    """
    Gets metrics from user's client machine.

    Args:
        user_id: User identifier

    Returns:
        Dict with client machine metrics
    """
    memory_total_gb = 16
    memory_used_gb = random.uniform(4, 15)
    memory_percent = (memory_used_gb / memory_total_gb) * 100

    return {
        "user_id": user_id,
        "machine_name": f"PC-{user_id[-4:].upper()}",
        "cpu_usage_percent": round(random.uniform(10, 90), 2),
        "memory_total_gb": memory_total_gb,
        "memory_used_gb": round(memory_used_gb, 2),
        "memory_available_gb": round(memory_total_gb - memory_used_gb, 2),
        "memory_used_percent": round(memory_percent, 2),
        "disk_space_gb": round(random.uniform(50, 500), 2),
        "running_processes": random.randint(80, 200),
        "top_memory_consumers": [
            {"name": "chrome.exe", "memory_mb": random.randint(500, 2000)},
            {"name": "outlook.exe", "memory_mb": random.randint(300, 1000)},
            {"name": "teams.exe", "memory_mb": random.randint(200, 800)}
        ]
    }
