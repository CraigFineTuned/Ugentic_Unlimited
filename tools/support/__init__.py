"""
Support Tools
Front-line user support and troubleshooting

Tools:
- get_user_profile: User account information
- check_user_permissions: Permission verification
- reset_user_password: Password reset
- unlock_user_account: Account unlock
- check_printer_status: Printer diagnostics
- verify_email_config: Email configuration check
- test_remote_access: VPN/remote access testing
- check_software_installation: Software verification
- get_recent_tickets: Support ticket history
- ask_questions: Information gathering with RAG
"""

from .get_user_profile import get_user_profile
from .check_user_permissions import check_user_permissions
from .reset_user_password import reset_user_password
from .unlock_user_account import unlock_user_account
from .check_printer_status import check_printer_status
from .verify_email_config import verify_email_config
from .test_remote_access import test_remote_access
from .check_software_installation import check_software_installation
from .get_recent_tickets import get_recent_tickets
from .ask_questions import ask_questions

__all__ = [
    'get_user_profile',
    'check_user_permissions',
    'reset_user_password',
    'unlock_user_account',
    'check_printer_status',
    'verify_email_config',
    'test_remote_access',
    'check_software_installation',
    'get_recent_tickets',
    'ask_questions',
]
