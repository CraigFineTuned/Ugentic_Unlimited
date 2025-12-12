"""
Manager Tools
Team coordination and management

Tools:
- get_technician_workload: Team workload status
- get_team_availability: Availability tracking
- check_skill_match: Skill-based assignment
- get_open_tickets: Ticket queue management
- get_sla_status: SLA compliance checking
- get_escalation_history: Escalation tracking
- search_knowledge_base: Knowledge base search
"""

from .get_technician_workload import get_technician_workload
from .get_team_availability import get_team_availability
from .check_skill_match import check_skill_match
from .get_open_tickets import get_open_tickets
from .get_sla_status import get_sla_status
from .get_escalation_history import get_escalation_history
from .search_knowledge_base import search_knowledge_base

__all__ = [
    'get_technician_workload',
    'get_team_availability',
    'check_skill_match',
    'get_open_tickets',
    'get_sla_status',
    'get_escalation_history',
    'search_knowledge_base',
]
