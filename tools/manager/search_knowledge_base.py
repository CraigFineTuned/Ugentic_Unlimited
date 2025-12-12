"""
Search Knowledge Base
Knowledge base search
"""

import random
from typing import Dict, Any


def search_knowledge_base(query: str) -> Dict[str, Any]:
    """
    Searches knowledge base for solutions.

    Args:
        query: Search query

    Returns:
        Dict with search results
    """
    results = []

    if random.random() > 0.3:
        num_results = random.randint(1, 5)
        for i in range(num_results):
            results.append({
                "article_id": f"KB-{random.randint(1000, 9999)}",
                "title": f"Solution for {query}",
                "relevance_score": random.uniform(0.6, 0.95),
                "solution_summary": f"To resolve {query}, follow these steps...",
                "success_rate": random.uniform(0.7, 0.98),
                "last_updated": "2025-09-15"
            })

    return {
        "query": query,
        "results_found": len(results),
        "top_result": results[0] if results else None,
        "all_results": results
    }
