"""
Tool Discovery System
Filesystem-based tool search and discovery for agents

Phase 2: Code Execution Migration
"""

import json
from typing import List, Dict, Any, Optional
from pathlib import Path


class ToolDiscovery:
    """
    Filesystem-based tool discovery system.
    Enables agents to search for and load tools on-demand.

    This replaces the old ToolRegistry approach where all tools
    were loaded into context at startup.

    Usage:
        discovery = ToolDiscovery()

        # Search for tools
        results = discovery.search("disk space")
        # Returns: [{'name': 'check_disk_space', 'domain': 'infrastructure', ...}]

        # List all tools in a domain
        tools = discovery.list_domain("network")

        # Get specific tool info
        tool = discovery.get_tool("check_disk_space", "infrastructure")
    """

    def __init__(self, tools_dir: str = None):
        """
        Initialize tool discovery.

        Args:
            tools_dir: Path to tools directory. Defaults to ./tools
        """
        if tools_dir:
            self.tools_dir = Path(tools_dir)
        else:
            self.tools_dir = Path(__file__).parent.parent

        self.metadata_file = self.tools_dir / "_utils" / "tool_metadata.json"
        self._metadata = None

    @property
    def metadata(self) -> Dict:
        """Lazy load metadata"""
        if self._metadata is None:
            self._metadata = self._load_metadata()
        return self._metadata

    def _load_metadata(self) -> Dict:
        """Load tool metadata from JSON file"""
        if self.metadata_file.exists():
            with open(self.metadata_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}

    def reload_metadata(self):
        """Force reload of metadata"""
        self._metadata = self._load_metadata()

    def search(
        self,
        query: str,
        domain: str = None,
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Search for tools matching query.

        Args:
            query: Search keywords (e.g., "disk space", "network latency")
            domain: Filter by domain (optional)
            limit: Maximum results to return

        Returns:
            List of matching tools with metadata, sorted by relevance
        """
        results = []
        query_lower = query.lower()
        query_words = set(query_lower.split())

        # Search across all domains or specific domain
        domains = [domain] if domain else [
            d for d in self.metadata.keys() if not d.startswith('_')
        ]

        for dom in domains:
            if dom not in self.metadata:
                continue

            for tool_name, tool_info in self.metadata[dom].items():
                score = self._calculate_relevance(
                    query_lower, query_words, tool_name, tool_info
                )

                if score > 0:
                    results.append({
                        'name': tool_name,
                        'domain': dom,
                        'path': f"tools.{dom}.{tool_name}",
                        'import_statement': f"from tools.{dom}.{tool_name} import {tool_name}",
                        'description': tool_info.get('description', ''),
                        'parameters': tool_info.get('parameters', {}),
                        'example': tool_info.get('example', ''),
                        'tags': tool_info.get('tags', []),
                        'relevance_score': score
                    })

        # Sort by relevance and return top results
        results.sort(key=lambda x: x['relevance_score'], reverse=True)
        return results[:limit]

    def _calculate_relevance(
        self,
        query_lower: str,
        query_words: set,
        tool_name: str,
        tool_info: Dict
    ) -> int:
        """Calculate relevance score for a tool"""
        score = 0
        tool_name_lower = tool_name.lower()

        # Exact match in tool name (highest weight)
        if query_lower in tool_name_lower:
            score += 20

        # Word matches in tool name
        tool_name_words = set(tool_name_lower.replace('_', ' ').split())
        name_matches = len(query_words & tool_name_words)
        score += name_matches * 10

        # Match in description
        description = tool_info.get('description', '').lower()
        if query_lower in description:
            score += 8
        desc_word_matches = len(query_words & set(description.split()))
        score += desc_word_matches * 3

        # Match in tags
        tags = [t.lower() for t in tool_info.get('tags', [])]
        for tag in tags:
            if query_lower in tag or tag in query_lower:
                score += 5
            if any(word in tag for word in query_words):
                score += 3

        return score

    def list_domain(self, domain: str) -> List[Dict[str, Any]]:
        """
        List all tools in a domain.

        Args:
            domain: Domain name (infrastructure, network, etc.)

        Returns:
            List of all tools in the domain
        """
        if domain not in self.metadata:
            return []

        return [
            {
                'name': name,
                'domain': domain,
                'path': f"tools.{domain}.{name}",
                'import_statement': f"from tools.{domain}.{name} import {name}",
                **info
            }
            for name, info in self.metadata[domain].items()
        ]

    def list_all_domains(self) -> List[str]:
        """List all available domains"""
        return [d for d in self.metadata.keys() if not d.startswith('_')]

    def get_tool(self, tool_name: str, domain: str) -> Optional[Dict[str, Any]]:
        """
        Get metadata for a specific tool.

        Args:
            tool_name: Name of the tool
            domain: Domain containing the tool

        Returns:
            Tool metadata or None if not found
        """
        if domain not in self.metadata:
            return None

        tool_info = self.metadata.get(domain, {}).get(tool_name)
        if tool_info:
            return {
                'name': tool_name,
                'domain': domain,
                'path': f"tools.{domain}.{tool_name}",
                'import_statement': f"from tools.{domain}.{tool_name} import {tool_name}",
                **tool_info
            }
        return None

    def get_tool_count(self) -> Dict[str, int]:
        """Get count of tools per domain"""
        return {
            domain: len(tools)
            for domain, tools in self.metadata.items()
            if not domain.startswith('_')
        }

    def format_for_agent(self, tools: List[Dict]) -> str:
        """
        Format tool list for agent consumption.

        Args:
            tools: List of tool metadata dicts

        Returns:
            Formatted string for LLM context
        """
        if not tools:
            return "No matching tools found."

        lines = ["Available tools:\n"]
        for tool in tools:
            lines.append(f"**{tool['name']}** ({tool['domain']})")
            lines.append(f"  Description: {tool['description']}")
            if tool.get('parameters'):
                params = ", ".join(
                    f"{k}: {v.get('type', 'any')}"
                    for k, v in tool['parameters'].items()
                )
                lines.append(f"  Parameters: {params}")
            if tool.get('example'):
                lines.append(f"  Example: {tool['example']}")
            lines.append("")

        return "\n".join(lines)


# Global instance for convenience
_discovery = None


def get_discovery() -> ToolDiscovery:
    """Get global ToolDiscovery instance"""
    global _discovery
    if _discovery is None:
        _discovery = ToolDiscovery()
    return _discovery


def search_tools(query: str, domain: str = None, limit: int = 5) -> List[Dict]:
    """
    Convenience function to search for tools.

    Args:
        query: Search keywords
        domain: Optional domain filter
        limit: Max results

    Returns:
        List of matching tools
    """
    return get_discovery().search(query, domain, limit)
