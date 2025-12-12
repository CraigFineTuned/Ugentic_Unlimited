"""
Query App Logs
Application log analysis
"""

import random
from datetime import datetime, timedelta
from typing import Dict, Any


def query_app_logs(app_name: str, user_id: str = None, hours: int = 1) -> Dict[str, Any]:
    """
    Gets application logs for specific user/timeframe.

    Args:
        app_name: Application name
        user_id: Optional user filter
        hours: Timeframe in hours

    Returns:
        Dict with log entries and error summary
    """
    log_levels = ["INFO", "WARNING", "ERROR", "CRITICAL"]
    num_entries = random.randint(10, 100)

    errors = []
    warnings = []
    crashes = []

    for i in range(num_entries):
        level = random.choice(log_levels)
        entry = {
            "timestamp": (datetime.now() - timedelta(minutes=random.randint(0, hours * 60))).isoformat(),
            "level": level,
            "message": f"{app_name} log entry {i+1}",
            "user_id": user_id
        }

        if level in ("ERROR", "CRITICAL"):
            errors.append(entry)
        elif level == "WARNING":
            warnings.append(entry)

        if random.random() < 0.1:
            crashes.append(entry)

    return {
        "application": app_name,
        "user_id": user_id,
        "timeframe_hours": hours,
        "total_entries": num_entries,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "crash_count": len(crashes),
        "errors": errors[:10],
        "recent_errors": errors[:5] if errors else []
    }
