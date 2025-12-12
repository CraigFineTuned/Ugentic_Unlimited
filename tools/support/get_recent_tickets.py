"""
Get Recent Tickets
Support ticket history
"""

import hashlib
from datetime import datetime
from typing import Dict, Any


def _hash_user_id(user_id: str) -> int:
    """Generate deterministic integer from user ID"""
    return int(hashlib.md5(user_id.encode()).hexdigest(), 16) % 100


def get_recent_tickets(username: str = None) -> Dict[str, Any]:
    """
    Gets recent support tickets for user or all users.

    Args:
        username: Optional user filter

    Returns:
        Dict with ticket list
    """
    if username:
        user_id = username.lower().replace(" ", "_")
        hash_val = _hash_user_id(user_id)
        ticket_count = 2 + (hash_val % 3)
    else:
        user_id = None
        ticket_count = 5

    tickets = []
    subjects = [
        "Password reset needed",
        "Cannot access shared drive",
        "Printer not working",
        "Email not syncing",
        "VPN connection issues"
    ]

    for i in range(ticket_count):
        tickets.append({
            "ticket_id": f"TKT-{1000 + i}",
            "user_id": user_id or f"user_{i}",
            "username": username or f"user_{i}",
            "subject": subjects[i % len(subjects)],
            "status": ["open", "in_progress", "resolved"][i % 3],
            "priority": ["low", "medium", "high"][i % 3],
            "created": datetime.now().isoformat(),
            "assigned_to": "IT Support"
        })

    return {
        "user_id": user_id,
        "username": username,
        "total_tickets": ticket_count,
        "open_tickets": len([t for t in tickets if t["status"] == "open"]),
        "tickets": tickets
    }
