"""
Check Firewall Rules
Firewall configuration inspection
"""

import random
from typing import Dict, Any


def check_firewall_rules(host: str = "localhost") -> Dict[str, Any]:
    """
    Gets firewall configuration and blocked ports.

    Args:
        host: Host to check

    Returns:
        Dict with firewall rules and blocked ports
    """
    return {
        "host": host,
        "firewall_enabled": True,
        "rules": [
            {"port": 22, "protocol": "tcp", "action": "allow", "source": "any"},
            {"port": 80, "protocol": "tcp", "action": "allow", "source": "any"},
            {"port": 443, "protocol": "tcp", "action": "allow", "source": "any"},
            {"port": 3389, "protocol": "tcp", "action": "deny", "source": "external"},
        ],
        "blocked_ports": [3389, 445, 1433],
        "recent_blocks": random.randint(0, 50)
    }
