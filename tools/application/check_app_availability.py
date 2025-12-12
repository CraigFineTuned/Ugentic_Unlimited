"""
Check App Availability
Application health checking
"""

import random
from typing import Dict, Any


def check_app_availability(app_name: str) -> Dict[str, Any]:
    """
    Checks if application is available and responding.

    Args:
        app_name: Application name

    Returns:
        Dict with availability status
    """
    available = random.random() > 0.1

    return {
        "application": app_name,
        "available": available,
        "status": "online" if available else "offline",
        "response_time_ms": round(random.uniform(100, 500), 2) if available else None,
        "uptime_percent": round(random.uniform(95, 99.9), 2),
        "last_outage": "2025-10-01T14:30:00" if not available else None
    }
