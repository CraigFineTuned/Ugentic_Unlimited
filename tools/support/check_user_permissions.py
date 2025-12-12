"""
Check User Permissions
Permission verification for resources
"""

import hashlib
from typing import Dict, Any


def _hash_user_id(user_id: str) -> int:
    """Generate deterministic integer from user ID"""
    return int(hashlib.md5(user_id.encode()).hexdigest(), 16) % 100


def check_user_permissions(username: str, resource: str) -> Dict[str, Any]:
    """
    Checks user permissions for a specific resource.

    Args:
        username: User identifier
        resource: Resource to check permissions for

    Returns:
        Dict with permission details
    """
    user_id = username.lower().replace(" ", "_")
    hash_val = _hash_user_id(user_id)

    if "john" in user_id.lower() and "smith" in user_id.lower():
        if "printer" in resource.lower() and "building a" in resource.lower():
            has_access = False
        else:
            has_access = hash_val % 2 == 0
    else:
        has_access = hash_val % 3 == 0

    return {
        "user_id": user_id,
        "username": username,
        "resource": resource,
        "has_access": has_access,
        "permission_level": ["read", "write", "admin"][hash_val % 3] if has_access else None,
        "granted_by": "IT Manager" if has_access else None,
        "expires": "2025-12-31" if has_access else None
    }
