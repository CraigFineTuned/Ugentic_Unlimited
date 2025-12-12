"""
Check Printer Status
Printer diagnostics
"""

import hashlib
from typing import Dict, Any


def check_printer_status(printer_name: str) -> Dict[str, Any]:
    """
    Checks printer status, paper, and toner levels.

    Args:
        printer_name: Printer identifier

    Returns:
        Dict with printer status details
    """
    hash_val = int(hashlib.md5(printer_name.encode()).hexdigest(), 16) % 100
    statuses = ["online", "offline", "paper_jam"]

    if "building a" in printer_name.lower():
        status = statuses[hash_val % 3]
    else:
        status = "online"

    return {
        "printer_name": printer_name,
        "status": status,
        "ip_address": f"192.168.1.{100 + (hash_val % 100)}",
        "jobs_in_queue": hash_val % 5,
        "paper_level": f"{80 + (hash_val % 20)}%",
        "toner_level": f"{70 + (hash_val % 30)}%",
        "last_job": "5 minutes ago" if status == "online" else "2 hours ago"
    }
