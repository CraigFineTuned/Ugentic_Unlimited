"""
Get App Error Rate
Error rate monitoring
"""

import random
from typing import Dict, Any


def get_app_error_rate(app_name: str, hours: int = 24) -> Dict[str, Any]:
    """
    Gets application error rate over timeframe.

    Args:
        app_name: Application name
        hours: Timeframe in hours

    Returns:
        Dict with error rate and breakdown
    """
    total_requests = random.randint(10000, 100000)
    error_count = random.randint(10, 500)
    error_rate = (error_count / total_requests) * 100

    status = "healthy" if error_rate < 1 else "warning" if error_rate < 5 else "critical"

    return {
        "application": app_name,
        "timeframe_hours": hours,
        "total_requests": total_requests,
        "error_count": error_count,
        "error_rate_percent": round(error_rate, 3),
        "status": status,
        "top_errors": [
            {"code": "500", "count": random.randint(10, 100)},
            {"code": "404", "count": random.randint(5, 50)},
            {"code": "503", "count": random.randint(1, 20)}
        ]
    }
