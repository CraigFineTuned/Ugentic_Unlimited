"""
Verify Email Config
Email configuration verification
"""

import hashlib
from datetime import datetime
from typing import Dict, Any


def _hash_user_id(user_id: str) -> int:
    """Generate deterministic integer from user ID"""
    return int(hashlib.md5(user_id.encode()).hexdigest(), 16) % 100


def verify_email_config(username: str) -> Dict[str, Any]:
    """
    Verifies email configuration for user.

    Args:
        username: User identifier

    Returns:
        Dict with email configuration status
    """
    user_id = username.lower().replace(" ", "_")
    hash_val = _hash_user_id(user_id)
    config_ok = hash_val % 100 > 20

    issues = []
    if not config_ok:
        issue_types = [
            "Incorrect server settings",
            "Authentication failure",
            "Port blocked",
            "SSL certificate issue"
        ]
        issues = [issue_types[hash_val % len(issue_types)]]

    return {
        "user_id": user_id,
        "username": username,
        "email": f"{user_id}@company.com",
        "configuration_ok": config_ok,
        "server": "mail.company.com",
        "port": 587,
        "ssl_enabled": True,
        "authentication": "working" if config_ok else "failed",
        "issues": issues if issues else None,
        "last_sync": datetime.now().isoformat() if config_ok else "Failed"
    }
