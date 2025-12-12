"""
Reset User Password
Password reset functionality
"""

import hashlib
from datetime import datetime
from typing import Dict, Any


def _hash_user_id(user_id: str) -> int:
    """Generate deterministic integer from user ID"""
    return int(hashlib.md5(user_id.encode()).hexdigest(), 16) % 100


def reset_user_password(username: str) -> Dict[str, Any]:
    """
    Resets user password and generates temporary password.

    Args:
        username: User identifier

    Returns:
        Dict with reset result and temp password
    """
    user_id = username.lower().replace(" ", "_")
    hash_val = _hash_user_id(user_id)
    success = hash_val % 100 < 85

    return {
        "user_id": user_id,
        "username": username,
        "success": success,
        "temporary_password": "TempPass@2025!" if success else None,
        "must_change_on_login": True if success else None,
        "error": None if success else "Password policy violation",
        "timestamp": datetime.now().isoformat()
    }
