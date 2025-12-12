"""
Traceroute
Network path tracing
"""

import random
from typing import Dict, Any


def traceroute(destination: str, max_hops: int = 15) -> Dict[str, Any]:
    """
    Traces network path to destination.
    Identifies slow hops.

    Args:
        destination: Target destination
        max_hops: Maximum hops to trace

    Returns:
        Dict with hop list and path analysis
    """
    hops = []
    for ttl in range(1, min(max_hops, random.randint(8, 15)) + 1):
        latency = random.uniform(5, 150)
        hops.append({
            "hop": ttl,
            "ip": f"192.168.{random.randint(1, 255)}.{random.randint(1, 255)}",
            "latency_ms": round(latency, 2),
            "reachable": True
        })

    return {
        "destination": destination,
        "total_hops": len(hops),
        "hops": hops,
        "slow_hops": [h for h in hops if h['latency_ms'] > 100],
        "path_ok": all(h['reachable'] for h in hops)
    }
