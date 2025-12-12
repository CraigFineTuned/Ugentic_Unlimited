"""
End-to-End Test: IT Support Agent with Code Execution Tools
Phase 2 Verification - Tests the complete flow:
1. Agent receives problem
2. Agent can search for tools
3. Agent can generate and execute code
4. Agent returns results
"""
import sys
sys.path.insert(0, 'src')

from ugentic.tools import search_tools, execute_code, list_tool_domains, validate_code


def test_tool_registration():
    """Test that code execution tools are accessible"""
    print("=" * 60)
    print("TEST 1: Tool Registration & Accessibility")
    print("=" * 60)

    # Test list_tool_domains
    domains = list_tool_domains()
    print(f"[OK] list_tool_domains: {domains['domains']}")
    assert domains['success'], "list_tool_domains failed"

    # Test search_tools
    results = search_tools("password reset")
    print(f"[OK] search_tools('password reset'): Found {results['tools_found']} tools")
    assert results['success'], "search_tools failed"

    # Test validate_code
    valid = validate_code("x = 1 + 1")
    print(f"[OK] validate_code: Valid = {valid['valid']}")
    assert valid['valid'], "validate_code failed for safe code"

    # Test validate_code blocks dangerous code
    invalid = validate_code("import os; os.system('rm -rf /')")
    print(f"[OK] validate_code (dangerous): Valid = {invalid['valid']}")
    assert not invalid['valid'], "validate_code should block dangerous code"

    print("\n[PASS] TEST 1 PASSED: All tools accessible\n")
    return True


def test_code_execution_flow():
    """Test the complete code execution flow"""
    print("=" * 60)
    print("TEST 2: Code Execution Flow")
    print("=" * 60)

    # Step 1: Search for relevant tools
    print("\nStep 1: Search for tools...")
    search_result = search_tools("user profile account")
    print(f"   Found {search_result['tools_found']} tools")
    for tool in search_result.get('tools', [])[:3]:
        print(f"   - {tool['name']}: {tool['description'][:50]}...")

    # Step 2: Generate and execute code
    print("\nStep 2: Execute code in sandbox...")
    code = '''
# Simple diagnostic code
from support.get_user_profile import get_user_profile

# Get user profile (parameter is 'username' not 'user_id')
result = get_user_profile(username="john.doe")

# Analyze results
print(f"User: {result.get('user_id', 'unknown')}")
print(f"Status: {result.get('account_status', 'unknown')}")
print(f"Department: {result.get('department', 'unknown')}")

# Check for issues
if result.get('account_status') == 'locked':
    print("ISSUE FOUND: Account is locked")
elif result.get('password_expires_in_days', 30) < 7:
    print(f"WARNING: Password expires in {result.get('password_expires_in_days')} days")
else:
    print("No immediate issues found")
'''

    exec_result = execute_code(code)
    print(f"   Execution success: {exec_result['success']}")
    print(f"   Validated: {exec_result['validated']}")
    print(f"   Executed: {exec_result['executed']}")

    if exec_result['success']:
        print(f"   Execution time: {exec_result['execution_time_ms']:.0f}ms")
        print(f"\n   Output:")
        for line in exec_result['output'].split('\n'):
            print(f"      {line}")
    else:
        print(f"   Error: {exec_result.get('error', 'unknown')}")
        return False

    print("\n[PASS] TEST 2 PASSED: Code execution working\n")
    return True


def test_agent_initialization():
    """Test IT Support agent initializes with code execution tools"""
    print("=" * 60)
    print("TEST 3: IT Support Agent Initialization")
    print("=" * 60)

    # Create a mock LLM for testing
    class MockLLM:
        def __call__(self, prompt):
            return "Mock response"

    from ugentic.agents.react_agents.itsupport_agent_react import ITSupportAgentReAct

    agent = ITSupportAgentReAct(llm=MockLLM())

    print(f"   Agent name: {agent.name}")
    print(f"   Tools registered: {agent.tools.count()}")

    # Check that code execution tools are registered
    tool_list = list(agent.tools.tools.keys())
    code_tools = ['search_tools', 'execute_code', 'list_tool_domains', 'validate_code']

    registered_code_tools = [t for t in code_tools if t in tool_list]
    print(f"   Code execution tools: {len(registered_code_tools)}/{len(code_tools)}")

    for tool in code_tools:
        if tool in tool_list:
            print(f"      [OK] {tool}")
        else:
            print(f"      [X] {tool} (MISSING)")

    assert len(registered_code_tools) == len(code_tools), "Not all code execution tools registered"

    print("\n[PASS] TEST 3 PASSED: Agent initialized with code execution tools\n")
    return True


def main():
    print("\n" + "=" * 60)
    print("PHASE 2 END-TO-END TEST: Code Execution Integration")
    print("=" * 60 + "\n")

    tests_passed = 0
    tests_total = 3

    try:
        if test_tool_registration():
            tests_passed += 1
    except Exception as e:
        print(f"[FAIL] TEST 1 FAILED: {e}\n")

    try:
        if test_code_execution_flow():
            tests_passed += 1
    except Exception as e:
        print(f"[FAIL] TEST 2 FAILED: {e}\n")

    try:
        if test_agent_initialization():
            tests_passed += 1
    except Exception as e:
        print(f"[FAIL] TEST 3 FAILED: {e}\n")

    print("=" * 60)
    print(f"RESULTS: {tests_passed}/{tests_total} tests passed")
    print("=" * 60)

    if tests_passed == tests_total:
        print("\n*** ALL TESTS PASSED - Phase 2 Code Execution Integration Complete! ***\n")
    else:
        print(f"\n*** {tests_total - tests_passed} test(s) failed ***\n")

    return tests_passed == tests_total


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
