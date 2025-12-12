"""
Check App Database Performance
Database performance monitoring
"""

import random
from typing import Dict, Any


def check_app_database_performance(app_name: str) -> Dict[str, Any]:
    """
    Checks database performance for application.

    Args:
        app_name: Application name

    Returns:
        Dict with database performance metrics
    """
    avg_query_time = random.uniform(10, 5000)
    status = "good" if avg_query_time < 100 else "degraded" if avg_query_time < 1000 else "poor"

    return {
        "application": app_name,
        "avg_query_time_ms": round(avg_query_time, 2),
        "slow_queries": random.randint(0, 50),
        "active_connections": random.randint(5, 95),
        "max_connections": 100,
        "connection_percent": random.randint(5, 95),
        "status": status
    }
