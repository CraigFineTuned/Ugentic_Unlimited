"""
Check Software Installation
Software verification
"""

import hashlib
from typing import Dict, Any


def _hash_user_id(user_id: str) -> int:
    """Generate deterministic integer from user ID"""
    return int(hashlib.md5(user_id.encode()).hexdigest(), 16) % 100


def check_software_installation(username: str, software_name: str) -> Dict[str, Any]:
    """
    Checks if software is installed on user's machine.

    Args:
        username: User identifier
        software_name: Software to check

    Returns:
        Dict with installation status
    """
    user_id = username.lower().replace(" ", "_")
    hash_val = _hash_user_id(user_id)
    installed = hash_val % 2 == 0

    return {
        "user_id": user_id,
        "username": username,
        "software": software_name,
        "installed": installed,
        "version": f"{(hash_val % 10) + 1}.{hash_val % 9}.{hash_val % 99}" if installed else None,
        "install_date": "2025-06-15" if installed else None,
        "license_valid": (hash_val % 3) != 0 if installed else None,
        "needs_update": (hash_val % 4) == 0 if installed else None
    }
