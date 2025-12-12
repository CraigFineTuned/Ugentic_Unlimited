# 🏗️ SYSTEM ARCHITECTURE

**Last Updated:** 2025-12-09
**Current Phase:** Phase 1 - MVP (Dissertation Architecture)
**Target Phase:** Phase 3 - Unlimited Scaling
**Update Frequency:** When architecture changes

---

## 📋 **ARCHITECTURE EVOLUTION OVERVIEW**

```
Phase 1 (Current)          Phase 2 (Planned)           Phase 3 (Target)
════════════════          ═════════════════           ════════════════
Single Instance           Code Execution               Distributed
Direct Tool Calls    →    Filesystem Tools      →     Auto-Scaling
Monolithic                Sandboxed Execution         Microservices
Local State               Local + Filtered            Distributed State
                          90% Token Savings           Unlimited Scale
```

---

## 🎯 **PHASE 1: CURRENT ARCHITECTURE** (Dissertation Baseline)

### **System Overview**
```
┌─────────────────────────────────────────────────────────┐
│                    app.py (Entry Point)                  │
└──────────────────────┬──────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
   ┌────▼────┐   ┌────▼────┐   ┌────▼────┐
   │   LLM   │   │   RAG   │   │ Memory  │
   │ (Ollama)│   │(ChromaDB│   │ System  │
   └────┬────┘   └────┬────┘   └────┬────┘
        │             │             │
        └──────────┬──┴─────────────┘
                   │
         ┌─────────▼──────────┐
         │  6 ReAct Agents    │
         │  ┌──────────────┐  │
         │  │ IT Manager   │  │ (Delegation Layer)
         │  └──────┬───────┘  │
         │         │          │
         │  ┌──────▼───────┐  │
         │  │Infrastructure│  │ (Orchestration Layer)
         │  │ (Orchestrator)  │
         │  └──────┬───────┘  │
         │         │          │
         │  ┌──────▼───────┐  │
         │  │ 4 Specialists│  │ (Execution Layer)
         │  │ - Network    │  │
         │  │ - App Support│  │
         │  │ - IT Support │  │
         │  │ - ServiceDesk│  │
         │  └──────┬───────┘  │
         └─────────┼──────────┘
                   │
         ┌─────────▼──────────┐
         │   Tool Registry    │
         │   (43 tools)       │
         │  ┌──────────────┐  │
         │  │Infrastructure│  │ (8 tools)
         │  │Network       │  │ (7 tools)
         │  │Application   │  │ (7 tools)
         │  │Support       │  │ (14 tools)
         │  │Manager       │  │ (7 tools)
         │  └──────────────┘  │
         └────────────────────┘
```

### **Key Components**

#### **1. Entry Point (app.py)**
- Initializes all system components
- Handles user input loop
- Coordinates investigation flow
- **Pattern:** Level 1 (IT Support) → Escalate → Specialist/Orchestrator

#### **2. LLM Layer**
- **Provider:** Ollama (local inference)
- **Model:** Configurable (default: reasoning model, fast: gemma:2b)
- **Purpose:** Powers ReAct reasoning for all agents
- **Connection:** ChatOllama from langchain_ollama

#### **3. RAG System (Knowledge Base)**
- **Vector DB:** ChromaDB 1.0.13
- **Embeddings:** Ollama embeddings (nomic-embed-text)
- **Splitter:** RecursiveCharacterTextSplitter
- **Purpose:** Provide context from IT documentation
- **Status:** Optional (works with empty KB)

#### **4. Agent Memory System**
- **Storage:** Vector-based memory with ChromaDB
- **Purpose:** Cross-session learning, investigation history
- **Features:** Track Ubuntu collaborations, success rates
- **Status:** Optional (graceful degradation)

#### **5. ReAct Agents (6 agents)**

**Agent Hierarchy:**
```
IT Manager (Strategic decisions, delegation)
    │
    ├─> Infrastructure (Orchestrator for Ubuntu collaboration)
    │       ├─> Network Support (Network issues)
    │       ├─> App Support (Application issues)
    │       └─> IT Support (Level 1, first responder)
    │
    └─> Service Desk Manager (Routing, escalation management)
```

**Agent Details:**
- **IT Support:** First responder, basic troubleshooting, escalates if needed
- **Service Desk Manager:** Routes escalations to appropriate specialist
- **Network Support:** Network diagnostics, connectivity issues
- **App Support:** Application performance, crashes, logs
- **Infrastructure:** System resources, servers, orchestration leader
- **IT Manager:** Strategic decisions, resource allocation

**ReAct Pattern:**
```
1. Thought: Analyze problem, decide next action
2. Action: Execute tool or request collaboration
3. Observation: Receive tool results or collaboration output
4. Reflection: Assess progress, plan next step
5. Repeat until solved or max iterations (10)
```

#### **6. Tool Registry**
- **Architecture:** Centralized registry per domain
- **Loading:** All tools loaded upfront into LLM context
- **Execution:** Direct function calls
- **Total Tools:** 43 across 5 domains

**Tool Breakdown:**
- Infrastructure tools (8): disk space, CPU, memory, services, etc.
- Network tools (7): ping, DNS, traceroute, bandwidth, etc.
- Application tools (7): logs, restart, config, performance, etc.
- Support tools (14): KB search, ticket creation, user lookup, etc.
- Manager tools (7): metrics, reports, resource allocation, etc.

#### **7. Ubuntu Orchestrator**
- **Purpose:** Multi-agent collaboration coordination
- **Trigger:** When single agent can't solve problem alone
- **Process:** Parallel investigation by multiple specialists → Synthesis
- **Philosophy:** "Ubuntu" - I am because we are (collective intelligence)

### **Current Architecture Issues**

❌ **Inefficiencies (per Anthropic Research):**
1. **Context Window Overload:** All 43 tool definitions loaded upfront (~thousands of tokens)
2. **Redundant Data Processing:** Intermediate results passed through model multiple times
3. **Scalability Limit:** Adding more tools increases context linearly
4. **Token Waste:** Only ~3-5 tools used per query, but all 43 in context

⚠️ **Blockers for "Unlimited" Vision:**
- Cannot scale beyond ~100 tools without severe degradation
- High LLM API costs (if using cloud LLM)
- Slow response times as tool count increases

---

## ⚡ **PHASE 2: CODE EXECUTION ARCHITECTURE** (Planned)

### **System Overview**
```
┌─────────────────────────────────────────────────────────┐
│                    app.py (Entry Point)                  │
└──────────────────────┬──────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
   ┌────▼────┐   ┌────▼────┐   ┌────▼────┐
   │   LLM   │   │   RAG   │   │ Memory  │
   │ (Ollama)│   │(ChromaDB│   │ System  │
   └────┬────┘   └────┬────┘   └────┬────┘
        │             │             │
        └──────────┬──┴─────────────┘
                   │
         ┌─────────▼──────────┐
         │  6 ReAct Agents    │
         │  (Code Generators) │
         └─────────┬──────────┘
                   │
                   │ Generates Python Code
                   │
         ┌─────────▼──────────┐
         │ Code Execution     │
         │ Sandbox            │
         │  ┌──────────────┐  │
         │  │ Security     │  │
         │  │ Resource     │  │
         │  │ Limits       │  │
         │  │ Monitoring   │  │
         │  └──────────────┘  │
         └─────────┬──────────┘
                   │ Accesses tools on-demand
                   │
         ┌─────────▼──────────┐
         │ Filesystem Tools   │
         │  ./tools/          │
         │    ├─infra/        │
         │    ├─network/      │
         │    ├─app/          │
         │    ├─support/      │
         │    └─manager/      │
         └────────────────────┘
```

### **Key Changes from Phase 1**

#### **1. Code-First Agent Reasoning**
**OLD (Phase 1):**
```python
Thought: "I should check disk space"
Action: {tool: "check_disk_space", params: {}}
Observation: {disk_usage: 95%, ...}
```

**NEW (Phase 2):**
```python
Thought: "I should check disk space and filter for high usage"
Action: Generate code:
    import tools.infrastructure.check_disk_space as disk
    result = disk.check("/")
    if result['usage_percent'] > 90:
        return {"alert": "HIGH", "usage": result['usage_percent']}
    return {"alert": "OK"}
Observation: {"alert": "HIGH", "usage": 95}
```

**Benefits:**
- Local filtering (only high usage returned, not all disk data)
- Multi-tool composition in single execution
- 90%+ token savings

#### **2. Filesystem Tool Discovery**
**OLD (Phase 1):**
```
All 43 tools loaded upfront → High context usage
```

**NEW (Phase 2):**
```
Agent explores ./tools/ → Finds needed tool → Loads on-demand
```

**Directory Structure:**
```
tools/
├── infrastructure/
│   ├── check_disk_space.py
│   ├── check_cpu_usage.py
│   ├── check_memory_usage.py
│   ├── check_service_status.py
│   └── ... (8 total)
├── network/
│   ├── ping_host.py
│   ├── check_dns_resolution.py
│   └── ... (7 total)
├── application/
│   └── ... (7 total)
├── support/
│   └── ... (14 total)
├── manager/
│   └── ... (7 total)
└── _utils/
    ├── search_tools.py (find tools by description)
    └── tool_metadata.json (tool index)
```

#### **3. Secure Code Execution Sandbox**
**Options Evaluated:**
- **Docker:** Strong isolation, production-ready (RECOMMENDED)
- **RestrictedPython:** Lightweight, Python-native
- **PyPy Sandbox:** Strong isolation, more overhead
- **gVisor:** Container security layer

**Security Measures:**
- No arbitrary file system access
- Network access restricted/blocked
- CPU limit: 1 core
- Memory limit: 512MB
- Time limit: 5 seconds per execution
- Input validation and sanitization

#### **4. Expected Performance**
- **Token Usage:** 90-98% reduction (per Anthropic: 150K → 2K tokens)
- **Response Time:** 40-60% faster (less context processing)
- **Cost Savings:** 95%+ on LLM API costs (if using cloud)
- **Scalability:** Can handle 100s of tools without degradation

---

## ♾️ **PHASE 3: UNLIMITED SCALING ARCHITECTURE** (Target)

### **System Overview**
```
                    ┌──────────────────┐
                    │  Load Balancer   │
                    │   API Gateway    │
                    └────────┬─────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
    ┌────▼────┐         ┌────▼────┐        ┌────▼────┐
    │ Agent   │         │ Agent   │        │ Agent   │
    │ Pod 1   │         │ Pod 2   │   ...  │ Pod N   │
    │(3-100)  │         │(3-100)  │        │(3-100)  │
    └────┬────┘         └────┬────┘        └────┬────┘
         │                   │                   │
         └───────────────────┼───────────────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
    ┌────▼─────┐      ┌─────▼─────┐      ┌─────▼─────┐
    │  Redis   │      │  Message  │      │PostgreSQL │
    │  Cache   │      │   Queue   │      │  (Agent   │
    │  (State) │      │(RabbitMQ) │      │  Memory)  │
    └──────────┘      └───────────┘      └───────────┘
                             │
                    ┌────────▼─────────┐
                    │   Orchestrator   │
                    │   Service        │
                    │(Distributed      │
                    │ Ubuntu)          │
                    └──────────────────┘
```

### **Key Components**

#### **1. Kubernetes Infrastructure**
- **Deployment:** Multiple agent pods with auto-scaling
- **Services:** Load balancing, service discovery
- **ConfigMaps:** Configuration management
- **Secrets:** Credentials, API keys
- **HPA:** Horizontal Pod Autoscaler (0 to 100+ pods)

#### **2. Agent Pods (Stateless)**
- Containerized agent runtime
- Code execution sandbox included
- Filesystem tools bundled
- Stateless design (state in Redis/PostgreSQL)
- Fast startup (<1 second)

#### **3. Distributed State**
- **Redis:** Session state, distributed locks, caching
- **PostgreSQL:** Agent memory, investigation history
- **Consistency:** Strong consistency for locks, eventual for memory

#### **4. Message Queue (RabbitMQ/Kafka)**
- Async task processing
- Pub/sub for agent collaboration events
- Dead letter queue for failed tasks
- Request routing and load distribution

#### **5. API Gateway**
- Rate limiting per client
- Authentication (OAuth2/JWT)
- Request routing based on agent type
- Circuit breakers for resilience

#### **6. Distributed Orchestrator**
- Agent discovery service
- Distributed collaboration protocol
- Consensus mechanism (Raft/Paxos)
- Failure detection and recovery

#### **7. Observability Stack**
- **Tracing:** Jaeger/Zipkin (distributed traces)
- **Metrics:** Prometheus (system/business metrics)
- **Logging:** ELK Stack (centralized logs)
- **Dashboards:** Grafana (visualization)
- **Alerting:** PagerDuty/Slack (critical alerts)

### **Scaling Behavior**

**Idle State (0 requests):**
- 0 agent pods running
- Minimal infrastructure (LB, DB, Redis)
- Cost: ~$10/month (infrastructure only)

**Low Load (1-10 req/min):**
- 3 agent pods
- Auto-scales up in ~30 seconds if needed
- Cost: ~$50/month

**Medium Load (10-100 req/min):**
- 10-30 agent pods
- Dynamic scaling based on queue depth
- Cost: ~$200/month

**High Load (100-1000 req/min):**
- 30-100 agent pods
- Burst handling with rapid scale-up
- Cost: ~$800/month

**Extreme Load (1000+ req/min):**
- 100+ agent pods
- Cluster autoscaling (add nodes)
- Cost: ~$2000+/month

### **High Availability**
- Multi-AZ deployment (3 availability zones)
- Database replication (primary + replicas)
- Redis cluster (3 nodes)
- No single point of failure
- Target SLA: 99.9% uptime

---

## 📊 **ARCHITECTURE COMPARISON**

| Aspect | Phase 1 (Current) | Phase 2 (Planned) | Phase 3 (Target) |
|--------|------------------|-------------------|------------------|
| **Deployment** | Single instance | Single instance | Kubernetes cluster |
| **Agents** | 6 agents, 1 instance | 6 agents, 1 instance | 6 types, 100+ instances |
| **Tool Loading** | Upfront (43 tools) | On-demand (filesystem) | On-demand (distributed) |
| **Execution** | Direct calls | Sandboxed code | Sandboxed + distributed |
| **State** | Local memory | Local memory | Distributed (Redis/PG) |
| **Scaling** | Manual (1 instance) | Manual (1 instance) | Auto (0 to 100+) |
| **Concurrency** | ~1 request at a time | ~10 concurrent | 1000+ concurrent |
| **Token Usage** | High (all tools) | Low (90% savings) | Low (maintained) |
| **Latency** | ~5 seconds | ~2 seconds | ~2 seconds (P50) |
| **Cost/Month** | $0 (local) or $500+ | $0 (local) or $50+ | $10-$2000+ (dynamic) |
| **Observability** | Logs only | Logs + metrics | Full stack (tracing) |
| **High Availability** | None | None | 99.9% uptime |

---

## 🔑 **KEY ARCHITECTURAL DECISIONS**

### **Phase 1 Decisions (Inherited from Dissertation)**
1. **LLM Provider:** Ollama (local) - Flexibility, no API costs
2. **ReAct Pattern:** Explicit reasoning loop - Transparency, debuggability
3. **Ubuntu Philosophy:** Multi-agent collaboration - Better solutions
4. **Hierarchical Agents:** Level 1 → Specialist → Orchestrator - Scalable delegation
5. **RAG System:** ChromaDB - Local, no external dependencies

### **Phase 2 Decisions (Planned)**
1. **Code Execution over Direct Calls:** 98% efficiency gain (Anthropic research)
2. **Filesystem Tool Discovery:** Scalable to 100s of tools
3. **Docker Sandbox:** Production-ready security
4. **Keep ReAct Pattern:** Extend for code generation, maintain transparency
5. **Preserve Ubuntu:** Adapt for code-first approach

### **Phase 3 Decisions (Planned)**
1. **Kubernetes:** Industry standard, cloud-agnostic
2. **Redis + PostgreSQL:** Proven distributed state solutions
3. **RabbitMQ:** Simpler than Kafka for our use case
4. **Prometheus + Grafana:** De facto standard for metrics
5. **Jaeger:** CNCF graduated project for tracing

---

## 🔗 **RELATED DOCUMENTS**

- **Features:** [`features.md`](./features.md)
- **Roadmap:** [`roadmap.md`](./roadmap.md)
- **Phase 2 Details:** [`phase-2-code-execution.md`](./phase-2-code-execution.md)
- **Phase 3 Details:** [`phase-3-unlimited-scale.md`](./phase-3-unlimited-scale.md)
- **Dependencies:** [`dependencies.md`](./dependencies.md)

---

**🎯 Current Architecture:** Phase 1 (Dissertation Baseline)
**📅 Next Evolution:** Phase 2 (Code Execution) - Starts after Phase 1 testing
**🚀 Target Architecture:** Phase 3 (Unlimited Scaling) - Production-ready distributed system
