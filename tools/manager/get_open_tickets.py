"""
Get Open Tickets
Ticket queue management
"""

import random
from typing import Dict, Any


def get_open_tickets() -> Dict[str, Any]:
    """
    Gets all open tickets in the queue.

    Returns:
        Dict with ticket queue details
    """
    ticket_count = random.randint(5, 25)
    tickets = []

    priorities = ["low", "medium", "high", "critical"]

    for i in range(ticket_count):
        priority = random.choice(priorities)
        tickets.append({
            "ticket_id": f"TKT-{random.randint(1000, 9999)}",
            "user": f"user_{random.randint(100, 999)}",
            "subject": random.choice([
                "Password reset",
                "Cannot access shared drive",
                "Printer issues",
                "Email problems",
                "VPN not connecting",
                "Application crash",
                "Slow performance"
            ]),
            "priority": priority,
            "status": "open",
            "age_hours": random.uniform(0.5, 48),
            "assigned_to": random.choice(["Tech_1", "Tech_2", "Tech_3", "Unassigned"]),
            "sla_breach_risk": priority in ["high", "critical"] and random.random() > 0.5
        })

    priority_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    tickets.sort(key=lambda x: (priority_order[x["priority"]], -x["age_hours"]))

    return {
        "total_open": ticket_count,
        "critical": len([t for t in tickets if t["priority"] == "critical"]),
        "high": len([t for t in tickets if t["priority"] == "high"]),
        "medium": len([t for t in tickets if t["priority"] == "medium"]),
        "low": len([t for t in tickets if t["priority"] == "low"]),
        "at_risk_of_sla_breach": len([t for t in tickets if t.get("sla_breach_risk")]),
        "unassigned": len([t for t in tickets if t["assigned_to"] == "Unassigned"]),
        "tickets": tickets[:10]
    }
