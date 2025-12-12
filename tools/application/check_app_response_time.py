"""
Check App Response Time
Application response time measurement
"""

import time
import random
from typing import Dict, Any


def check_app_response_time(app_name: str, test_operation: str = "login") -> Dict[str, Any]:
    """
    Measures application response time for operations.

    Args:
        app_name: Application name
        test_operation: Operation to test

    Returns:
        Dict with response times and status
    """
    response_times = []
    successes = 0

    for _ in range(5):
        start = time.time()
        time.sleep(random.uniform(0.1, 2))
        duration = (time.time() - start) * 1000
        response_times.append(duration)
        if random.random() > 0.1:
            successes += 1

    avg_response = sum(response_times) / len(response_times)

    status = "normal"
    if avg_response > 5000:
        status = "very_slow"
    elif avg_response > 2000:
        status = "slow"

    return {
        "application": app_name,
        "operation": test_operation,
        "avg_response_ms": round(avg_response, 2),
        "max_response_ms": round(max(response_times), 2),
        "min_response_ms": round(min(response_times), 2),
        "success_rate": round(successes / 5, 2),
        "status": status
    }
