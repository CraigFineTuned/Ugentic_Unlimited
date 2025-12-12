"""
Measure Server Response Time
Server response performance testing
"""

import time
import random
from datetime import datetime
from typing import Dict, Any


def measure_server_response_time(server_name: str = "localhost") -> Dict[str, Any]:
    """
    Measures server response time for basic operations.

    Args:
        server_name: Server identifier

    Returns:
        Dict with response time in ms and status
    """
    # Simulate response time measurement
    start = time.time()
    time.sleep(random.uniform(0.01, 0.5))  # Simulate operation
    duration = (time.time() - start) * 1000  # ms

    status = "normal"
    if duration > 500:
        status = "slow"
    elif duration > 1000:
        status = "very_slow"

    return {
        "server": server_name,
        "response_time_ms": round(duration, 2),
        "status": status,
        "timestamp": datetime.now().isoformat()
    }
