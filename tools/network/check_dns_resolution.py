"""
Check DNS Resolution
DNS resolution testing
"""

import socket
import time
from typing import Dict, Any


def check_dns_resolution(domain: str = "google.com") -> Dict[str, Any]:
    """
    Tests DNS resolution for a domain.

    Args:
        domain: Domain name to resolve

    Returns:
        Dict with resolved IP and timing
    """
    try:
        start = time.time()
        ip_address = socket.gethostbyname(domain)
        duration = (time.time() - start) * 1000

        return {
            "success": True,
            "domain": domain,
            "ip_address": ip_address,
            "resolution_time_ms": round(duration, 2),
            "status": "working"
        }
    except socket.gaierror as e:
        return {
            "success": False,
            "domain": domain,
            "error": str(e),
            "status": "failed"
        }
