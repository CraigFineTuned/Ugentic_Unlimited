"""
Get User Session Data
User session information
"""

import random
from datetime import datetime
from typing import Dict, Any


def get_user_session_data(user_id: str, app_name: str = None) -> Dict[str, Any]:
    """
    Gets active session information for user.

    Args:
        user_id: User identifier
        app_name: Optional application filter

    Returns:
        Dict with session details
    """
    return {
        "user_id": user_id,
        "application": app_name,
        "active_sessions": random.randint(1, 3),
        "session_duration_minutes": random.randint(5, 240),
        "last_activity": datetime.now().isoformat(),
        "ip_address": f"192.168.{random.randint(1, 255)}.{random.randint(1, 255)}",
        "device_type": random.choice(["desktop", "laptop", "mobile"]),
        "logged_in": True
    }
