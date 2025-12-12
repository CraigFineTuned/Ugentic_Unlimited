"""
Get User Profile
User account information retrieval
"""

import hashlib
from typing import Dict, Any


def _hash_user_id(user_id: str) -> int:
    """Generate deterministic integer from user ID"""
    return int(hashlib.md5(user_id.encode()).hexdigest(), 16) % 100


def get_user_profile(username: str) -> Dict[str, Any]:
    """
    Gets user profile information including account status.

    Args:
        username: User identifier

    Returns:
        Dict with user profile details
    """
    user_id = username.lower().replace(" ", "_")
    hash_val = _hash_user_id(user_id)
    departments = ["IT", "HR", "Finance", "Operations", "Marketing"]
    statuses = ["active", "locked", "disabled"]

    dept_idx = hash_val % len(departments)
    status_idx = (hash_val // len(departments)) % len(statuses)

    if "john" in user_id.lower() and "smith" in user_id.lower():
        account_status = "locked"
    else:
        account_status = statuses[status_idx]

    return {
        "user_id": user_id,
        "username": username,
        "email": f"{user_id}@company.com",
        "department": departments[dept_idx],
        "account_status": account_status,
        "last_login": "2025-10-16T08:30:00",
        "password_expires_days": 45 + (hash_val % 45),
        "groups": ["Domain Users", "VPN Users"]
    }
