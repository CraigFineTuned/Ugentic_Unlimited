# 🏗️ ARCHITECTURE V2: CODE EXECUTION SYSTEM

**Version:** 2.0
**Date:** 2025-12-09
**Phase:** Phase 2 - Code Execution Migration
**Status:** Design Complete, Implementation Pending

---

## 🎯 **DESIGN OBJECTIVES**

### **Primary Goals**
1. **Token Efficiency**: Achieve 90-98% reduction in token usage per query
2. **Unlimited Scalability**: Support 100s-1000s of tools without performance degradation
3. **Security First**: Secure code execution with comprehensive sandboxing
4. **Functional Parity**: Maintain 100% of Phase 1 functionality
5. **Performance**: Maintain or improve response times despite sandbox overhead

### **Success Metrics**
- Token usage: <10% of Phase 1 baseline (target: ~2,000 tokens vs 20,000+)
- Tool discovery time: <500ms
- Code execution time: <2 seconds per operation
- Security: 0 critical vulnerabilities
- Functionality: 100% test coverage passes

---

## 📊 **ARCHITECTURE COMPARISON**

### **Phase 1 (Current) - Direct Tool Calling**
```
User Query
    ↓
Agent receives ALL 43 tool definitions (~15,000 tokens)
    ↓
LLM selects tool from full registry
    ↓
Direct function call: tool.execute(params)
    ↓
Full result returned to LLM context
    ↓
Repeat for each tool needed
```

**Problems:**
- All tool definitions always in context (wasteful)
- Intermediate results bloat context
- Cannot scale beyond ~100 tools
- High token costs

### **Phase 2 (Target) - Code Execution**
```
User Query
    ↓
Agent searches filesystem for relevant tools (~100 tokens)
    ↓
LLM generates Python code using discovered tools
    ↓
Code executes in secure sandbox
    ↓
Local filtering/processing of results
    ↓
Only final summary returned to LLM (~200 tokens)
```

**Benefits:**
- Only relevant tool metadata in context (90% savings)
- Local data processing (no intermediate context bloat)
- Can scale to 1000s of tools
- Dramatically lower costs

---

## 🏗️ **SYSTEM ARCHITECTURE**

### **High-Level Flow**
```
┌─────────────────────────────────────────────────────────────┐
│                     User Query Input                         │
└───────────────────────────┬─────────────────────────────────┘
                            │
                ┌───────────▼──────────┐
                │   ReAct Agent        │
                │   (LLM Reasoning)    │
                └───────────┬──────────┘
                            │
                            │ Thought: "I need to check server metrics"
                            │
                ┌───────────▼──────────┐
                │  Tool Discovery      │
                │  search_tools("disk")│
                │  Returns metadata    │
                └───────────┬──────────┘
                            │
                            │ Found: check_disk_space.py (description, params)
                            │
                ┌───────────▼──────────┐
                │  Code Generator      │
                │  (LLM generates code)│
                │                      │
                │  from tools.infra... │
                │  result = check...   │
                │  filtered = ...      │
                │  print(filtered)     │
                └───────────┬──────────┘
                            │
                            │ Python code (200-500 tokens)
                            │
                ┌───────────▼──────────┐
                │   Sandbox Executor   │
                │   - Docker container │
                │   - Resource limits  │
                │   - File restrictions│
                │   - Network isolation│
                └───────────┬──────────┘
                            │
                            │ Executes code safely
                            │
                ┌───────────▼──────────┐
                │   Filesystem Tools   │
                │   ./tools/           │
                │   - infrastructure/  │
                │   - network/         │
                │   - application/     │
                │   - support/         │
                │   - manager/         │
                └───────────┬──────────┘
                            │
                            │ Tool execution results
                            │
                ┌───────────▼──────────┐
                │  Result Filtering    │
                │  (Inside sandbox)    │
                │  Summarize, filter   │
                └───────────┬──────────┘
                            │
                            │ Filtered result (small)
                            │
                ┌───────────▼──────────┐
                │  Observation         │
                │  "Disk usage: 85%... │
                └───────────┬──────────┘
                            │
                ┌───────────▼──────────┐
                │  ReAct Continues     │
                │  Next thought/action │
                └──────────────────────┘
```

---

## 📂 **FILESYSTEM STRUCTURE**

### **Directory Layout**
```
Ugentic_Unlimited/
├── tools/                              # All executable tools (NEW)
│   ├── infrastructure/
│   │   ├── check_disk_space.py
│   │   ├── check_server_metrics.py
│   │   ├── check_server_logs.py
│   │   ├── check_service_status.py
│   │   ├── check_process_list.py
│   │   ├── measure_server_response_time.py
│   │   ├── get_system_uptime.py
│   │   └── check_backup_status.py     # (8 tools)
│   │
│   ├── network/
│   │   ├── ping_host.py
│   │   ├── check_dns_resolution.py
│   │   ├── trace_route.py
│   │   ├── check_port_status.py
│   │   ├── measure_bandwidth.py
│   │   ├── check_network_interface.py
│   │   └── scan_network.py            # (7 tools)
│   │
│   ├── application/
│   │   ├── check_app_logs.py
│   │   ├── restart_app_service.py
│   │   ├── check_app_config.py
│   │   ├── measure_app_performance.py
│   │   ├── test_app_endpoint.py
│   │   ├── check_database_connection.py
│   │   └── analyze_app_errors.py      # (7 tools)
│   │
│   ├── support/
│   │   ├── search_knowledge_base.py
│   │   ├── create_ticket.py
│   │   ├── lookup_user.py
│   │   ├── check_recent_tickets.py
│   │   ├── escalate_ticket.py
│   │   ├── send_notification.py
│   │   ├── log_interaction.py
│   │   ├── get_user_history.py
│   │   ├── check_sla_status.py
│   │   ├── assign_ticket.py
│   │   ├── update_ticket_status.py
│   │   ├── get_resolution_templates.py
│   │   ├── check_known_issues.py
│   │   └── generate_report.py         # (14 tools)
│   │
│   ├── manager/
│   │   ├── review_team_metrics.py
│   │   ├── allocate_resources.py
│   │   ├── prioritize_incidents.py
│   │   ├── generate_status_report.py
│   │   ├── analyze_trends.py
│   │   ├── plan_capacity.py
│   │   └── approve_escalation.py      # (7 tools)
│   │
│   ├── _utils/                         # Utility functions
│   │   ├── search_tools.py            # Tool discovery
│   │   ├── tool_metadata.json         # Index for fast search
│   │   ├── import_helpers.py          # Safe imports
│   │   └── validation.py              # Parameter validation
│   │
│   └── README.md                       # Tool developer guide
│
├── src/
│   ├── ugentic/
│   │   ├── sandbox/                    # Sandbox system (NEW)
│   │   │   ├── executor.py            # Main sandbox executor
│   │   │   ├── docker_sandbox.py      # Docker-based sandbox
│   │   │   ├── resource_limits.py     # CPU/memory/time limits
│   │   │   ├── security_policy.py     # Security rules
│   │   │   └── monitoring.py          # Execution monitoring
│   │   │
│   │   ├── core/
│   │   │   ├── react_engine_v2.py     # Updated for code gen (MODIFIED)
│   │   │   ├── tool_discovery.py      # Filesystem search (NEW)
│   │   │   ├── code_generator.py      # Code generation (NEW)
│   │   │   └── ... (existing)
│   │   │
│   │   └── tools/                      # Legacy (DEPRECATED in Phase 2)
│   │       └── ... (will be removed after migration)
│
└── tests/
    ├── sandbox/                        # Sandbox tests
    │   ├── test_security.py
    │   ├── test_resource_limits.py
    │   └── test_execution.py
    │
    └── tools/                          # Tool migration tests
        └── test_all_tools.py
```

---

## 🔒 **SECURITY ARCHITECTURE**

### **Sandbox Strategy: Docker Containers**

**Decision Rationale:**
- **Winner**: Docker containers
- **Why**: Best balance of security, isolation, and practicality
- **Alternatives Considered**:
  - ❌ RestrictedPython: Too weak for production (can be escaped)
  - ❌ PyPy Sandbox: Deprecated, not maintained
  - ✅ Docker: Industry-standard, strong isolation, well-tested
  - 🟡 gVisor: Excellent but adds complexity (future enhancement)
  - 🟡 WebAssembly: Not mature for Python yet (future option)

### **Sandbox Implementation**

#### **1. Docker Container Setup**
```python
# src/ugentic/sandbox/docker_sandbox.py

import docker
from typing import Dict, Any
import tempfile
import os

class DockerSandbox:
    """
    Secure code execution in Docker container
    """

    def __init__(self):
        self.client = docker.from_env()
        self.image = "ugentic-sandbox:latest"  # Custom image
        self.resource_limits = {
            'mem_limit': '512m',      # 512MB RAM max
            'cpu_quota': 50000,       # 50% of 1 CPU
            'pids_limit': 100,        # Max 100 processes
        }

    def execute_code(self, code: str, timeout: int = 30) -> Dict[str, Any]:
        """
        Execute Python code in isolated container

        Args:
            code: Python code to execute
            timeout: Max execution time in seconds

        Returns:
            Execution result with stdout, stderr, exit_code
        """
        try:
            # Create temporary file with code
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                code_file = f.name

            # Run container with strict limits
            container = self.client.containers.run(
                self.image,
                command=f"python /code/script.py",
                volumes={
                    code_file: {'bind': '/code/script.py', 'mode': 'ro'}
                },
                mem_limit=self.resource_limits['mem_limit'],
                cpu_quota=self.resource_limits['cpu_quota'],
                pids_limit=self.resource_limits['pids_limit'],
                network_mode='none',  # No network access
                detach=True,
                remove=True
            )

            # Wait for completion with timeout
            exit_code = container.wait(timeout=timeout)
            stdout = container.logs(stdout=True, stderr=False).decode('utf-8')
            stderr = container.logs(stdout=False, stderr=True).decode('utf-8')

            return {
                'success': exit_code['StatusCode'] == 0,
                'stdout': stdout,
                'stderr': stderr,
                'exit_code': exit_code['StatusCode']
            }

        except docker.errors.ContainerError as e:
            return {
                'success': False,
                'error': f"Container error: {str(e)}",
                'stdout': '',
                'stderr': str(e)
            }
        except Exception as e:
            return {
                'success': False,
                'error': f"Execution error: {str(e)}",
                'stdout': '',
                'stderr': str(e)
            }
        finally:
            # Cleanup temporary file
            if os.path.exists(code_file):
                os.remove(code_file)
```

#### **2. Security Layers**
```
Layer 1: Docker Container Isolation
  ├─ Separate filesystem namespace
  ├─ No network access (network_mode='none')
  ├─ Read-only tool volumes
  └─ Non-root user inside container

Layer 2: Resource Limits
  ├─ CPU: 50% of 1 core max
  ├─ Memory: 512MB max
  ├─ Process limit: 100 processes
  ├─ Execution timeout: 30 seconds
  └─ No disk writes (read-only mounts)

Layer 3: Code Validation
  ├─ AST parsing before execution
  ├─ Banned imports: os.system, subprocess, socket, etc.
  ├─ Syntax validation
  └─ Size limits (<10KB code)

Layer 4: Monitoring & Logging
  ├─ All executions logged
  ├─ Resource usage tracked
  ├─ Anomaly detection
  └─ Kill switches for abuse
```

#### **3. Dockerfile for Sandbox**
```dockerfile
# docker/sandbox.Dockerfile

FROM python:3.12-slim

# Create non-root user
RUN useradd -m -u 1000 sandbox && \
    mkdir -p /tools /code && \
    chown -R sandbox:sandbox /code

# Install minimal dependencies
COPY requirements-sandbox.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements-sandbox.txt

# Copy tools (read-only)
COPY --chown=root:root tools/ /tools/
RUN chmod -R 555 /tools

# Switch to non-root user
USER sandbox
WORKDIR /code

# Default command
CMD ["python"]
```

---

## 🔍 **TOOL DISCOVERY SYSTEM**

### **Metadata Index**
```json
// tools/_utils/tool_metadata.json
{
  "infrastructure": {
    "check_disk_space": {
      "path": "infrastructure/check_disk_space.py",
      "description": "Checks disk space on all mounted drives. Returns usage percentages and critical alerts.",
      "parameters": {
        "server_name": {"type": "str", "default": "localhost", "required": false}
      },
      "tags": ["disk", "storage", "space", "filesystem"],
      "category": "diagnostics",
      "example": "check_disk_space('server01')"
    },
    "check_server_metrics": {
      "path": "infrastructure/check_server_metrics.py",
      "description": "Checks actual server CPU, memory, disk usage. Returns real-time performance data.",
      "parameters": {
        "server_name": {"type": "str", "default": "localhost", "required": false}
      },
      "tags": ["server", "metrics", "cpu", "memory", "performance"],
      "category": "monitoring",
      "example": "check_server_metrics('prod-web-01')"
    }
    // ... 41 more tools
  },
  "network": { /* 7 tools */ },
  "application": { /* 7 tools */ },
  "support": { /* 14 tools */ },
  "manager": { /* 7 tools */ }
}
```

### **Search Implementation**
```python
# tools/_utils/search_tools.py

import json
from typing import List, Dict, Any
from pathlib import Path

class ToolDiscovery:
    """
    Filesystem-based tool discovery
    Enables on-demand tool loading
    """

    def __init__(self, tools_dir: str = "./tools"):
        self.tools_dir = Path(tools_dir)
        self.metadata = self._load_metadata()

    def _load_metadata(self) -> Dict:
        """Load tool metadata index"""
        metadata_file = self.tools_dir / "_utils" / "tool_metadata.json"
        with open(metadata_file, 'r') as f:
            return json.load(f)

    def search(self, query: str, domain: str = None, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for tools matching query

        Args:
            query: Search keywords (e.g., "disk space")
            domain: Filter by domain (optional)
            limit: Max results to return

        Returns:
            List of matching tools with metadata
        """
        results = []
        query_lower = query.lower()

        # Search across all domains or specific domain
        domains = [domain] if domain else self.metadata.keys()

        for dom in domains:
            if dom == "_utils":
                continue

            for tool_name, tool_info in self.metadata[dom].items():
                # Score relevance
                score = 0

                # Check tool name
                if query_lower in tool_name.lower():
                    score += 10

                # Check description
                if query_lower in tool_info['description'].lower():
                    score += 5

                # Check tags
                for tag in tool_info.get('tags', []):
                    if query_lower in tag.lower():
                        score += 3

                if score > 0:
                    results.append({
                        'name': tool_name,
                        'domain': dom,
                        'path': tool_info['path'],
                        'description': tool_info['description'],
                        'parameters': tool_info['parameters'],
                        'example': tool_info.get('example', ''),
                        'score': score
                    })

        # Sort by relevance and return top results
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[:limit]

    def list_domain(self, domain: str) -> List[Dict[str, Any]]:
        """List all tools in a domain"""
        if domain not in self.metadata:
            return []

        return [
            {
                'name': name,
                'domain': domain,
                **info
            }
            for name, info in self.metadata[domain].items()
        ]

    def get_tool(self, tool_name: str, domain: str) -> Dict[str, Any]:
        """Get specific tool metadata"""
        return self.metadata.get(domain, {}).get(tool_name, None)
```

---

## 🧠 **CODE GENERATION SYSTEM**

### **Agent Prompt Update**
```python
# src/ugentic/core/react_engine_v2.py

CODE_EXECUTION_PROMPT = """
You are an IT support agent with access to diagnostic tools through CODE EXECUTION.

**How to use tools:**
1. Search for relevant tools using: search_tools("your keywords")
2. Review the tool descriptions and parameters
3. Write Python code to execute the tools
4. Process and filter results in your code
5. Print only the essential information you need

**Example:**
Thought: I need to check disk space on the server
Action: Execute Code
```python
from tools.infrastructure.check_disk_space import check_disk_space

result = check_disk_space(server_name="prod-web-01")
if result['status'] == 'critical':
    print(f"CRITICAL: Disk at {result['disk_percent']}%")
    print(f"Free space: {result['disk_free_gb']} GB")
else:
    print(f"Disk OK: {result['disk_percent']}% used")
```

**Benefits of this approach:**
- You can filter large results before returning them
- You can combine multiple tools in one execution
- You can do calculations and transformations locally
- You save tokens by only returning summaries

**Current query:** {query}

**Previous observations:** {history}

**Your reasoning:**
Thought: [Your analysis]
Action: [Either "Execute Code" or "Search Tools" or "Final Answer"]
[Your code or search query or final answer]
"""
```

### **Code Generator**
```python
# src/ugentic/core/code_generator.py

from typing import Dict, Any
import ast

class CodeGenerator:
    """
    Validates and prepares LLM-generated code for execution
    """

    BANNED_IMPORTS = [
        'os.system',
        'subprocess',
        'socket',
        'urllib',
        'requests',
        'eval',
        'exec',
        'compile',
        '__import__'
    ]

    def validate_code(self, code: str) -> Dict[str, Any]:
        """
        Validate code for security issues

        Args:
            code: Python code to validate

        Returns:
            Validation result
        """
        try:
            # Parse AST
            tree = ast.parse(code)

            # Check for banned imports
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        if any(banned in alias.name for banned in self.BANNED_IMPORTS):
                            return {
                                'valid': False,
                                'error': f"Banned import: {alias.name}"
                            }

                if isinstance(node, ast.ImportFrom):
                    if any(banned in node.module for banned in self.BANNED_IMPORTS):
                        return {
                            'valid': False,
                            'error': f"Banned import: {node.module}"
                        }

            # Check code size
            if len(code) > 10000:  # 10KB limit
                return {
                    'valid': False,
                    'error': "Code exceeds 10KB size limit"
                }

            return {'valid': True}

        except SyntaxError as e:
            return {
                'valid': False,
                'error': f"Syntax error: {str(e)}"
            }

    def prepare_execution(self, code: str) -> str:
        """
        Prepare code for execution (add imports, error handling)

        Args:
            code: User's code

        Returns:
            Enhanced code ready for execution
        """
        # Add standard safety wrapper
        wrapper = f"""
import sys
import traceback

try:
{self._indent_code(code, 4)}
except Exception as e:
    print(f"ERROR: {{type(e).__name__}}: {{str(e)}}", file=sys.stderr)
    traceback.print_exc(file=sys.stderr)
    sys.exit(1)
"""
        return wrapper

    def _indent_code(self, code: str, spaces: int) -> str:
        """Add indentation to code"""
        indent = ' ' * spaces
        return '\n'.join(indent + line for line in code.split('\n'))
```

---

## 📊 **PERFORMANCE OPTIMIZATIONS**

### **1. Tool Metadata Caching**
- Load `tool_metadata.json` once at startup
- Keep in-memory index for instant searches
- Update only on tool changes (watched by filesystem monitor)

### **2. Docker Container Pooling**
```python
# src/ugentic/sandbox/container_pool.py

class ContainerPool:
    """
    Pre-warmed Docker containers for faster execution
    """

    def __init__(self, pool_size: int = 3):
        self.pool_size = pool_size
        self.available = []
        self.in_use = []
        self._warm_pool()

    def _warm_pool(self):
        """Pre-create containers"""
        for _ in range(self.pool_size):
            container = self._create_container()
            self.available.append(container)

    def acquire(self) -> docker.Container:
        """Get container from pool"""
        if self.available:
            container = self.available.pop()
            self.in_use.append(container)
            return container
        else:
            # Pool exhausted, create new
            return self._create_container()

    def release(self, container: docker.Container):
        """Return container to pool"""
        if container in self.in_use:
            self.in_use.remove(container)

        # Reset container state
        self._reset_container(container)

        # Add back to pool if not full
        if len(self.available) < self.pool_size:
            self.available.append(container)
        else:
            container.remove(force=True)
```

**Impact**: Reduces container startup from ~2s to ~100ms

### **3. Parallel Tool Execution**
```python
# Allow agents to execute multiple tools in parallel
# within the same code block

code = """
from concurrent.futures import ThreadPoolExecutor

def check_all_servers():
    servers = ['web-01', 'web-02', 'db-01']

    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [
            executor.submit(check_server_metrics, server)
            for server in servers
        ]
        results = [f.result() for f in futures]

    return results

results = check_all_servers()
for r in results:
    if r['status'] != 'normal':
        print(f"ALERT: {r['server']} - {r['status']}")
"""
```

---

## 🧪 **TESTING STRATEGY**

### **Test Coverage Areas**

#### **1. Security Testing**
```python
# tests/sandbox/test_security.py

def test_cannot_escape_sandbox():
    """Verify sandbox isolation"""
    malicious_code = """
    import os
    os.system('rm -rf /')  # Should fail
    """
    result = sandbox.execute(malicious_code)
    assert result['success'] == False
    assert 'Banned import' in result['error']

def test_resource_limits():
    """Verify CPU/memory limits enforced"""
    resource_hog = """
    # Try to consume infinite memory
    data = []
    while True:
        data.append([0] * 1000000)
    """
    result = sandbox.execute(resource_hog, timeout=5)
    assert result['success'] == False  # Killed by resource limit

def test_network_isolation():
    """Verify no network access"""
    network_code = """
    import socket
    s = socket.socket()
    s.connect(('google.com', 80))
    """
    result = sandbox.execute(network_code)
    assert result['success'] == False
```

#### **2. Functional Testing**
```python
# tests/tools/test_all_tools.py

def test_all_tools_migrate_successfully():
    """Verify all 43 tools work in new architecture"""
    discovery = ToolDiscovery()

    domains = ['infrastructure', 'network', 'application', 'support', 'manager']
    total_tools = 0

    for domain in domains:
        tools = discovery.list_domain(domain)
        total_tools += len(tools)

        for tool in tools:
            # Test each tool can be imported and executed
            result = sandbox.execute(f"""
from tools.{domain}.{tool['name']} import {tool['name']}
result = {tool['name']}()
print('SUCCESS')
""")
            assert result['success'] == True
            assert 'SUCCESS' in result['stdout']

    assert total_tools == 43  # All tools migrated
```

#### **3. Performance Testing**
```python
# tests/performance/test_token_efficiency.py

def test_token_reduction_vs_phase1():
    """Verify >90% token reduction"""
    # Phase 1 baseline: ~20,000 tokens (all tool definitions)
    phase1_tokens = measure_phase1_tokens()

    # Phase 2: Only search results + code
    phase2_tokens = measure_phase2_tokens()

    reduction_percent = ((phase1_tokens - phase2_tokens) / phase1_tokens) * 100

    assert reduction_percent > 90  # Must achieve 90%+ reduction
    print(f"Token reduction: {reduction_percent:.1f}%")
```

---

## 🔄 **MIGRATION STRATEGY**

### **Phase 2A: Sandbox Implementation (Week 1)**
1. **Day 1-2**: Docker sandbox setup
   - Create Dockerfile
   - Implement DockerSandbox class
   - Add resource limits
   - Test security isolation

2. **Day 3-4**: Code validation & execution
   - Implement CodeGenerator
   - Add AST validation
   - Test code execution flow
   - Add monitoring

3. **Day 5**: Container pooling
   - Implement ContainerPool
   - Performance optimization
   - Load testing

### **Phase 2B: Tool Migration (Week 2)**
1. **Day 1**: Filesystem structure
   - Create ./tools/ directory
   - Migrate infrastructure tools (8)
   - Generate metadata

2. **Day 2**: Remaining domains
   - Migrate network tools (7)
   - Migrate application tools (7)
   - Update metadata

3. **Day 3**: Support & Manager tools
   - Migrate support tools (14)
   - Migrate manager tools (7)
   - Complete metadata index

4. **Day 4**: Tool discovery
   - Implement ToolDiscovery
   - Test search functionality
   - Optimize search speed

5. **Day 5**: Agent integration
   - Update ReactEngine prompts
   - Test end-to-end flow
   - Performance tuning

### **Phase 2C: Testing & Validation (Week 3)**
1. **Day 1-2**: Comprehensive testing
   - Security tests
   - Functional tests
   - Performance benchmarks

2. **Day 3**: Documentation
   - Update architecture.md
   - Create developer guide
   - Security best practices

3. **Day 4-5**: Cleanup & optimization
   - Remove old ToolRegistry
   - Final performance tuning
   - Production readiness

---

## 📏 **SUCCESS CRITERIA**

### **Must Have (Go/No-Go)**
- ✅ Security: 0 critical vulnerabilities, sandbox escape impossible
- ✅ Functionality: 100% of Phase 1 features work
- ✅ Token Reduction: >90% reduction achieved
- ✅ Performance: Response time ≤ Phase 1
- ✅ Testing: >85% code coverage

### **Should Have**
- Container startup < 200ms (with pooling)
- Tool discovery < 500ms
- Support for 100+ tools demonstrated

### **Nice to Have**
- Parallel tool execution working
- Advanced monitoring dashboard
- Auto-scaling sandbox pool

---

## 🚀 **NEXT STEPS**

1. **Immediate** (Today):
   - Review this architecture document
   - Get approval from stakeholders
   - Set up development environment

2. **This Week**:
   - Implement Docker sandbox
   - Migrate first 8 infrastructure tools
   - Create proof-of-concept

3. **Next Week**:
   - Complete tool migration
   - Agent integration
   - Testing

4. **Week 3**:
   - Documentation
   - Performance optimization
   - Production deployment

---

## 📚 **REFERENCES**

- **Anthropic Research**: "Code Execution with MCP" - 98.7% efficiency gain demonstrated
- **Docker Security**: Best practices for container isolation
- **Python Sandboxing**: AST validation patterns
- **Phase 1 Architecture**: `architecture.md`
- **Tool Inventory**: 43 tools across 5 domains

---

**Document Status**: ✅ Complete
**Next Action**: Begin Phase 2A implementation
**Owner**: Claude (Phase 2 Implementation Lead)
**Review Date**: 2025-12-10
