"""
Get Technician Workload
Team workload monitoring
"""

import random
from typing import Dict, Any


def get_technician_workload() -> Dict[str, Any]:
    """
    Gets current workload for all technicians.

    Returns:
        Dict with technician workload details
    """
    technicians = []

    for i in range(3):
        tech_name = f"Tech_{i+1}"
        open_tickets = random.randint(2, 15)
        technicians.append({
            "name": tech_name,
            "status": random.choice(["available", "busy", "on_break"]),
            "open_tickets": open_tickets,
            "avg_resolution_time_hours": random.uniform(1, 24),
            "specialization": random.choice(["general", "network", "applications"]),
            "workload_level": "high" if open_tickets > 10 else "medium" if open_tickets > 5 else "low"
        })

    return {
        "total_technicians": len(technicians),
        "available_technicians": len([t for t in technicians if t["status"] == "available"]),
        "total_open_tickets": sum(t["open_tickets"] for t in technicians),
        "technicians": technicians,
        "team_capacity": random.choice(["available", "moderate", "overloaded"])
    }
