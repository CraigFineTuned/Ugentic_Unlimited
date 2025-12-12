"""
Get Escalation History
Escalation tracking
"""

import random
from datetime import datetime
from typing import Dict, Any


def get_escalation_history() -> Dict[str, Any]:
    """
    Gets recent escalation history.

    Returns:
        Dict with escalation details
    """
    escalation_count = random.randint(2, 10)
    escalations = []

    for i in range(escalation_count):
        escalations.append({
            "ticket_id": f"TKT-{random.randint(1000, 9999)}",
            "escalated_from": "IT Support",
            "escalated_to": random.choice(["Infrastructure", "Network Support", "App Support"]),
            "reason": random.choice([
                "Requires specialist knowledge",
                "Server-level issue",
                "Network infrastructure",
                "Application bug",
                "Performance issue"
            ]),
            "timestamp": datetime.now().isoformat(),
            "resolution_status": random.choice(["pending", "in_progress", "resolved"])
        })

    return {
        "total_escalations_today": escalation_count,
        "most_escalated_to": "Infrastructure",
        "common_reasons": [
            "Requires specialist knowledge",
            "Server-level issue"
        ],
        "escalations": escalations[:5]
    }
