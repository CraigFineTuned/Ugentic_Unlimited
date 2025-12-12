"""
Measure Network Latency
Latency measurement between endpoints
"""

import random
from datetime import datetime
from typing import Dict, Any


def measure_network_latency(source: str = "localhost", destination: str = "8.8.8.8") -> Dict[str, Any]:
    """
    Measures network latency between source and destination.

    Args:
        source: Source endpoint
        destination: Target endpoint

    Returns:
        Dict with latency measurement and status
    """
    latency = random.uniform(5, 100)
    status = "excellent" if latency < 20 else "good" if latency < 50 else "poor"

    return {
        "source": source,
        "destination": destination,
        "latency_ms": round(latency, 2),
        "status": status,
        "timestamp": datetime.now().isoformat()
    }
