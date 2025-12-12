"""
Get Network Utilization
Network statistics and traffic monitoring
"""

import psutil
from typing import Dict, Any


def get_network_utilization(interface: str = "eth0") -> Dict[str, Any]:
    """
    Gets current network utilization and statistics.

    Args:
        interface: Network interface name

    Returns:
        Dict with traffic statistics
    """
    try:
        net_io = psutil.net_io_counters(pernic=True)

        if interface in net_io:
            stats = net_io[interface]
            return {
                "interface": interface,
                "bytes_sent": stats.bytes_sent,
                "bytes_recv": stats.bytes_recv,
                "packets_sent": stats.packets_sent,
                "packets_recv": stats.packets_recv,
                "errors_in": stats.errin,
                "errors_out": stats.errout,
                "drops_in": stats.dropin,
                "drops_out": stats.dropout
            }
        else:
            stats = psutil.net_io_counters()
            return {
                "interface": "default",
                "bytes_sent": stats.bytes_sent,
                "bytes_recv": stats.bytes_recv,
                "packets_sent": stats.packets_sent,
                "packets_recv": stats.packets_recv
            }
    except Exception as e:
        return {
            "interface": interface,
            "error": str(e)
        }
