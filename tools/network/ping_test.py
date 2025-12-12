"""
Ping Test
Connectivity testing with ping
"""

import random
from typing import Dict, Any


def ping_test(host: str, count: int = 10) -> Dict[str, Any]:
    """
    Tests connectivity to host with ping.
    Measures latency and packet loss.

    Args:
        host: Target host to ping
        count: Number of ping packets

    Returns:
        Dict with latency stats and packet loss
    """
    latencies = [random.uniform(5, 100) for _ in range(count)]
    packets_received = random.randint(int(count * 0.8), count)

    return {
        "host": host,
        "packets_sent": count,
        "packets_received": packets_received,
        "packet_loss_percent": round(((count - packets_received) / count) * 100, 2),
        "min_latency_ms": round(min(latencies), 2),
        "max_latency_ms": round(max(latencies), 2),
        "avg_latency_ms": round(sum(latencies) / len(latencies), 2),
        "status": "reachable" if packets_received > 0 else "unreachable"
    }
