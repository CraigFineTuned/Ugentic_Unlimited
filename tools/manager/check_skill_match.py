"""
Check Skill Match
Skill-based assignment matching
"""

import random
from typing import Dict, Any


def check_skill_match(issue_type: str) -> Dict[str, Any]:
    """
    Checks which technician is best suited for issue type.

    Args:
        issue_type: Type of issue to match

    Returns:
        Dict with matched technicians
    """
    technicians_by_skill = {
        "network": ["Tech_1", "Tech_3"],
        "application": ["Tech_2", "Tech_3"],
        "hardware": ["Tech_1"],
        "user_account": ["Tech_2", "Tech_3"],
        "general": ["Tech_1", "Tech_2", "Tech_3"]
    }

    matched_techs = technicians_by_skill.get(issue_type.lower(), technicians_by_skill["general"])

    return {
        "issue_type": issue_type,
        "matched_technicians": matched_techs,
        "best_match": random.choice(matched_techs),
        "match_confidence": random.uniform(0.7, 0.95),
        "estimated_resolution_time_hours": random.uniform(0.5, 4)
    }
