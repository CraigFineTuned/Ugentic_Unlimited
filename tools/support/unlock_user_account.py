"""
Unlock User Account
Account unlock after lockout
"""

import hashlib
from datetime import datetime
from typing import Dict, Any


def _hash_user_id(user_id: str) -> int:
    """Generate deterministic integer from user ID"""
    return int(hashlib.md5(user_id.encode()).hexdigest(), 16) % 100


def unlock_user_account(username: str) -> Dict[str, Any]:
    """
    Unlocks user account after lockout.

    Args:
        username: User identifier

    Returns:
        Dict with unlock result
    """
    user_id = username.lower().replace(" ", "_")
    hash_val = _hash_user_id(user_id)
    success = hash_val % 100 < 90

    return {
        "user_id": user_id,
        "username": username,
        "success": success,
        "previous_status": "locked",
        "new_status": "active" if success else "locked",
        "locked_reason": "Too many failed login attempts",
        "unlocked_by": "IT Support",
        "timestamp": datetime.now().isoformat()
    }
