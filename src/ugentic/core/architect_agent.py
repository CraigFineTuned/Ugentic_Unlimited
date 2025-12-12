"""
Architect Agent - Meta-Observer & Living Documentation System

The Architect Agent is the "system conscience" that:
- Monitors ALL agent activities in real-time
- Maintains living architecture documentation in Obsidian
- Detects anomalies and patterns
- Captures learnings automatically
- Tracks workflow progression

Everything flows through this agent for observation and documentation.
"""

import asyncio
from datetime import datetime
from typing import Dict, List, Any, Optional
from pathlib import Path
import logging

from .event_bus import EventBus, AgentEvent, EventType
from .obsidian_vault import ObsidianVault

logger = logging.getLogger(__name__)


class ArchitectAgent:
    """
    Meta-agent that observes and documents the entire system.

    This agent operates in the background, never blocking agent operations.
    It provides a perpetual "source of truth" for system state and history.
    """

    def __init__(
        self,
        event_bus: EventBus,
        obsidian_vault_path: str,
        logger_instance: Optional[logging.Logger] = None
    ):
        """
        Initialize Architect Agent.

        Args:
            event_bus: Event bus for system-wide events
            obsidian_vault_path: Path to Obsidian vault
            logger_instance: Optional logger instance
        """
        self.event_bus = event_bus
        self.vault = ObsidianVault(obsidian_vault_path)
        self.logger = logger_instance or logger

        # State tracking
        self.active_investigations: Dict[str, Dict[str, Any]] = {}
        self.agent_stats: Dict[str, Dict[str, Any]] = {}
        self.system_state: Dict[str, Any] = {
            'agents': [],
            'total_tools': 43,
            'recent_changes': []
        }

        # Subscribe to all events
        self.event_bus.subscribe_all(self._handle_event)

        self.logger.info(f"Architect Agent initialized (vault: {obsidian_vault_path})")

    async def _handle_event(self, event: AgentEvent):
        """
        Central event handler - routes to specific handlers.

        Args:
            event: Event to handle
        """
        try:
            if event.event_type == EventType.INVESTIGATION_START:
                await self._handle_investigation_start(event)
            elif event.event_type == EventType.ITERATION_COMPLETE:
                await self._handle_iteration_complete(event)
            elif event.event_type == EventType.INVESTIGATION_END:
                await self._handle_investigation_end(event)
            elif event.event_type == EventType.COLLABORATION_TRIGGERED:
                await self._handle_collaboration(event)
            elif event.event_type == EventType.ANOMALY_DETECTED:
                await self._handle_anomaly(event)
            elif event.event_type == EventType.LEARNING_CAPTURED:
                await self._handle_learning(event)
            else:
                self.logger.debug(f"Unhandled event type: {event.event_type.value}")

        except Exception as e:
            self.logger.error(f"Error handling event: {e}", exc_info=True)

    async def _handle_investigation_start(self, event: AgentEvent):
        """Handle investigation start event"""
        inv_id = event.investigation_id
        agent_name = event.agent_name
        query = event.data.get('query', 'Unknown query')

        self.logger.info(f"Investigation started: {inv_id} ({agent_name})")

        # Track investigation
        self.active_investigations[inv_id] = {
            'agent': agent_name,
            'query': query,
            'start_time': event.timestamp,
            'iterations': [],
            'status': 'ACTIVE'
        }

        # Update vault
        self.vault.update_daily_activity(agent_name, inv_id, event.data)
        self.vault.create_investigation_log(inv_id, agent_name, query)

        # Update agent stats
        if agent_name not in self.agent_stats:
            self.agent_stats[agent_name] = {
                'investigations_count': 0,
                'total_iterations': 0,
                'successes': 0
            }
        self.agent_stats[agent_name]['investigations_count'] += 1

    async def _handle_iteration_complete(self, event: AgentEvent):
        """Handle iteration complete event"""
        inv_id = event.investigation_id
        iteration = event.data.get('iteration', 0)
        action = event.data.get('action', 'Unknown action')
        observation = event.data.get('observation', 'No observation')

        if inv_id in self.active_investigations:
            self.active_investigations[inv_id]['iterations'].append({
                'iteration': iteration,
                'action': action,
                'observation': observation,
                'timestamp': event.timestamp
            })

            # Update vault
            self.vault.update_investigation_iteration(inv_id, iteration, action, observation)

            # Update agent stats
            agent_name = self.active_investigations[inv_id]['agent']
            if agent_name in self.agent_stats:
                self.agent_stats[agent_name]['total_iterations'] += 1

    async def _handle_investigation_end(self, event: AgentEvent):
        """Handle investigation end event"""
        inv_id = event.investigation_id
        success = event.data.get('success', False)

        if inv_id in self.active_investigations:
            inv_data = self.active_investigations[inv_id]
            inv_data['status'] = 'COMPLETED' if success else 'FAILED'
            inv_data['end_time'] = event.timestamp

            agent_name = inv_data['agent']

            # Update agent stats
            if agent_name in self.agent_stats:
                if success:
                    self.agent_stats[agent_name]['successes'] += 1

                # Update agent profile in vault
                stats = self.agent_stats[agent_name]
                avg_iterations = stats['total_iterations'] / max(stats['investigations_count'], 1)
                success_rate = (stats['successes'] / max(stats['investigations_count'], 1)) * 100

                self.vault.update_agent_profile(agent_name, {
                    'agent_type': 'Specialist',
                    'investigations_count': stats['investigations_count'],
                    'avg_iterations': avg_iterations,
                    'success_rate': success_rate
                })

            # Generate workflow diagram
            workflow_steps = [
                {
                    'agent': agent_name,
                    'action': iter_data['action'],
                    'result': iter_data['observation'][:100] + '...' if len(iter_data['observation']) > 100 else iter_data['observation']
                }
                for iter_data in inv_data['iterations']
            ]

            if workflow_steps:
                self.vault.generate_workflow_diagram(inv_id, workflow_steps)

            # Capture learning if notable
            if len(inv_data['iterations']) <= 3 and success:
                # Quick resolution - success pattern
                self.vault.capture_learning('SUCCESS', {
                    'context': f"{agent_name} resolved in {len(inv_data['iterations'])} iterations",
                    'observation': f"Query: {inv_data['query'][:100]}",
                    'recommendation': f"Tool sequence: {' → '.join([iter['action'][:30] for iter in inv_data['iterations']])}",
                    'investigation_id': inv_id,
                    'agent': agent_name
                })

            # Remove from active
            del self.active_investigations[inv_id]

            self.logger.info(f"Investigation completed: {inv_id} (success={success})")

    async def _handle_collaboration(self, event: AgentEvent):
        """Handle Ubuntu orchestration collaboration event"""
        inv_id = event.investigation_id
        agents_involved = event.data.get('agents', [])

        self.logger.info(f"Collaboration triggered: {inv_id} (agents={agents_involved})")

        # Track as notable event
        self.system_state['recent_changes'].append({
            'timestamp': event.timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            'description': f"Ubuntu orchestration: {', '.join(agents_involved)}"
        })

        # Update architecture state
        self.vault.update_architecture_state(self.system_state)

    async def _handle_anomaly(self, event: AgentEvent):
        """Handle anomaly detection event"""
        anomaly_type = event.data.get('anomaly_type', 'Unknown')
        details = event.data.get('details', 'No details')

        self.logger.warning(f"Anomaly detected: {anomaly_type}")

        # Capture as learning
        self.vault.capture_learning('ANOMALY', {
            'context': f"Anomaly type: {anomaly_type}",
            'observation': details,
            'recommendation': event.data.get('recommendation', 'Investigate further'),
            'investigation_id': event.investigation_id,
            'agent': event.agent_name
        })

    async def _handle_learning(self, event: AgentEvent):
        """Handle explicit learning capture event"""
        category = event.data.get('category', 'SUCCESS')
        learning_data = event.data.get('learning', {})

        self.vault.capture_learning(category, learning_data)

    async def monitor(self):
        """
        Background monitoring loop.

        Periodically updates system state and checks for long-running investigations.
        """
        while True:
            try:
                # Update system state every 60 seconds
                await asyncio.sleep(60)

                # Check for stuck investigations
                now = datetime.now()
                for inv_id, inv_data in list(self.active_investigations.items()):
                    duration = (now - inv_data['start_time']).total_seconds()

                    if duration > 300:  # 5 minutes
                        self.logger.warning(f"Long-running investigation: {inv_id} ({duration:.0f}s)")

                        # Emit anomaly event
                        await self.event_bus.publish(AgentEvent(
                            event_type=EventType.ANOMALY_DETECTED,
                            timestamp=now,
                            agent_name=inv_data['agent'],
                            investigation_id=inv_id,
                            data={
                                'anomaly_type': 'LONG_INVESTIGATION',
                                'details': f"Investigation running for {duration:.0f}s",
                                'recommendation': 'Consider intervention or timeout'
                            }
                        ))

                # Update architecture state
                self.vault.update_architecture_state(self.system_state)

            except Exception as e:
                self.logger.error(f"Error in monitoring loop: {e}", exc_info=True)

    def get_stats(self) -> Dict[str, Any]:
        """Get Architect Agent statistics"""
        return {
            'active_investigations': len(self.active_investigations),
            'total_agents_tracked': len(self.agent_stats),
            'agent_stats': self.agent_stats,
            'system_state': self.system_state
        }
