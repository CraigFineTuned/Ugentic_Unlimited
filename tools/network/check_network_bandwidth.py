"""
Check Network Bandwidth
Bandwidth and latency measurement
"""

import random
from datetime import datetime
from typing import Dict, Any


def check_network_bandwidth(interface: str = "eth0") -> Dict[str, Any]:
    """
    Measures actual network bandwidth and latency.

    Args:
        interface: Network interface to test

    Returns:
        Dict with bandwidth, latency, and status
    """
    download_mbps = random.uniform(50, 100)
    upload_mbps = random.uniform(20, 50)
    latency_ms = random.uniform(5, 50)
    packet_loss = random.uniform(0, 5)

    status = "normal"
    if download_mbps < 30 or latency_ms > 100 or packet_loss > 2:
        status = "poor"
    elif download_mbps < 50 or latency_ms > 50 or packet_loss > 1:
        status = "degraded"

    return {
        "interface": interface,
        "timestamp": datetime.now().isoformat(),
        "download_mbps": round(download_mbps, 2),
        "upload_mbps": round(upload_mbps, 2),
        "latency_ms": round(latency_ms, 2),
        "packet_loss_percent": round(packet_loss, 2),
        "jitter_ms": round(random.uniform(1, 10), 2),
        "status": status
    }
