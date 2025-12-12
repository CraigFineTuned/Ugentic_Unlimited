"""
Get SLA Status
SLA compliance checking
"""

import random
from typing import Dict, Any


def get_sla_status(ticket_id: str) -> Dict[str, Any]:
    """
    Gets SLA status for specific ticket.

    Args:
        ticket_id: Ticket identifier

    Returns:
        Dict with SLA details
    """
    priority = random.choice(["low", "medium", "high", "critical"])
    sla_hours = {"critical": 2, "high": 4, "medium": 8, "low": 24}[priority]
    age_hours = random.uniform(0, sla_hours * 1.5)
    remaining_hours = max(0, sla_hours - age_hours)

    return {
        "ticket_id": ticket_id,
        "priority": priority,
        "sla_target_hours": sla_hours,
        "ticket_age_hours": round(age_hours, 2),
        "remaining_hours": round(remaining_hours, 2),
        "sla_status": "breached" if remaining_hours <= 0 else "at_risk" if remaining_hours < 1 else "ok",
        "percent_time_used": round((age_hours / sla_hours) * 100, 1)
    }
