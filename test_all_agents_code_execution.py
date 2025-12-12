"""
Test: All Agents Code Execution Integration
Verifies that all operational agents have code execution tools registered.
"""
import sys
sys.path.insert(0, 'src')


class MockLLM:
    """Mock LLM for testing"""
    def __call__(self, prompt):
        return 'Mock response'
    def invoke(self, prompt):
        return type('Response', (), {'content': 'Mock response'})()


def test_agent(name, agent_class, **kwargs):
    """Test a single agent for code execution tools"""
    print(f"\n{'='*50}")
    print(f"Testing: {name}")
    print('='*50)

    agent = agent_class(llm=MockLLM(), **kwargs)

    code_tools = ['search_tools', 'execute_code', 'list_tool_domains', 'validate_code']
    registered = [t for t in code_tools if t in agent.tools.tools]

    print(f"   Agent: {agent.name}")
    print(f"   Total tools: {agent.tools.count()}")
    print(f"   Code execution tools: {len(registered)}/4")

    for tool in code_tools:
        status = "[OK]" if tool in registered else "[X]"
        print(f"      {status} {tool}")

    success = len(registered) == 4
    if success:
        print(f"\n   [PASS] {name} has all code execution tools")
    else:
        print(f"\n   [FAIL] {name} missing code execution tools")

    return success


def main():
    print("\n" + "="*60)
    print("ALL AGENTS CODE EXECUTION TEST")
    print("="*60)

    results = []

    # Test IT Support
    from ugentic.agents.react_agents.itsupport_agent_react import ITSupportAgentReAct
    results.append(("IT Support", test_agent("IT Support", ITSupportAgentReAct)))

    # Test Network Support
    from ugentic.agents.react_agents.network_agent_react import NetworkSupportAgentReAct
    results.append(("Network Support", test_agent("Network Support", NetworkSupportAgentReAct)))

    # Test Infrastructure
    from ugentic.agents.react_agents.infrastructure_agent_react import InfrastructureAgentReAct
    results.append(("Infrastructure", test_agent("Infrastructure", InfrastructureAgentReAct, orchestrator=False)))

    # Test App Support
    from ugentic.agents.react_agents.app_support_agent_react import AppSupportAgentReAct
    results.append(("App Support", test_agent("App Support", AppSupportAgentReAct)))

    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)

    passed = sum(1 for _, success in results if success)
    total = len(results)

    for name, success in results:
        status = "[PASS]" if success else "[FAIL]"
        print(f"   {status} {name}")

    print(f"\nResults: {passed}/{total} agents passed")

    if passed == total:
        print("\n*** ALL AGENTS HAVE CODE EXECUTION TOOLS ***\n")
        return True
    else:
        print(f"\n*** {total - passed} agent(s) failed ***\n")
        return False


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
