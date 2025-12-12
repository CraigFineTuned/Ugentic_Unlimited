# UGENTIC UNLIMITED

**Multi-Agent IT Support Simulation Platform**

![Status](https://img.shields.io/badge/status-Phase%202%20Complete-brightgreen)
![Phase](https://img.shields.io/badge/next-Phase%203%20Planned-blue)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Docker](https://img.shields.io/badge/docker-sandbox-orange)

---

## About This Project

**Ugentic Unlimited** is an ambitious personal project evolving a dissertation research prototype into a comprehensive **organizational simulation platform**. It demonstrates how AI agents can collaborate using **Ubuntu philosophy** ("I am because we are") to solve complex IT support scenarios.

### Current State (Phase 2 Complete)

A fully working multi-agent system with:
- **5 Specialized AI Agents** - IT Support, Network, Infrastructure, App Support, IT Manager
- **Secure Docker Sandbox** - Code execution in isolated containers (~535ms)
- **4-Layer Security Model** - AST validation, Docker isolation, network isolation, resource limits
- **39 Diagnostic Tools** - Across 5 domains (infrastructure, network, application, support, manager)
- **ReAct Pattern** - Reasoning + Acting for intelligent investigations
- **Architect Agent** - Background meta-observer monitoring all workflows

### Future Vision (Phase 3 Planned)

Transform into a **comprehensive workplace simulation interface**:

- **Interactive Gradio Interface** - Select departments, roles, and specialists
- **Organizational Hierarchy** - Top-down and bottom-up management structures
- **Interconnected Staff** - Agents linked as real company employees
- **Real-Time Simulation** - Watch operations unfold with live analytics
- **Comprehensive Dashboards** - Visualizations, reports, and animations
- **Customizable Settings** - Predefined scenarios and custom configurations

---

## Project Progress

```
Phase 1 (MVP Setup)        [####################] 100% COMPLETE
Phase 2 (Code Execution)   [####################] 100% COMPLETE
Phase 3 (Simulation UI)    [--------------------]   0% PLANNED
Overall                    [#############-------]  67%
```

---

## Quick Start

```powershell
# Prerequisites: Python 3.12, Docker Desktop, Ollama

# 1. Clone and setup
git clone https://github.com/CraigFineTuned/Ugentic_Unlimited.git
cd Ugentic_Unlimited
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# 2. Start Ollama
ollama serve
ollama pull llama3.2

# 3. Run the application
python app.py
```

---

## Architecture

```
                    User Interface (Gradio)
                            |
                    Ubuntu Orchestrator
                            |
        +-------------------+-------------------+
        |           |           |           |
   IT Support   Network   Infrastructure  App Support
     Agent       Agent        Agent         Agent
        |           |           |           |
        +-------------------+-------------------+
                            |
                   Docker Sandbox
                  (Secure Execution)
                            |
                    Architect Agent
                  (Background Observer)
```

---

## Key Features

| Feature | Description |
|---------|-------------|
| Multi-Agent Collaboration | Agents work together using Ubuntu philosophy |
| Secure Code Execution | Docker sandbox with 4-layer security |
| Tool Discovery | Filesystem-based tool search and loading |
| ReAct Pattern | Reasoning + Acting for investigations |
| Event-Driven Architecture | EventBus for agent communication |
| Obsidian Integration | Vault-based knowledge logging |

---

## Documentation

| Document | Purpose |
|----------|---------|
| [planning/roadmap.md](planning/roadmap.md) | Project timeline and phases |
| [planning/ARCHITECTURE_V2.md](planning/ARCHITECTURE_V2.md) | System design |
| [planning/phase-3-unlimited-scale.md](planning/phase-3-unlimited-scale.md) | Phase 3 vision |

---

## Project Status

**This project is currently paused** after completing Phase 2. Phase 3 represents an ambitious expansion into a full workplace simulation platform. Development will resume when time permits.

### Completed
- Multi-agent IT support system
- Secure Docker sandbox execution
- 39 diagnostic tools across 5 domains
- Full agent integration with code execution
- Comprehensive planning documentation

### Planned (Phase 3)
- Gradio-based simulation interface
- Department and role selection
- Organizational hierarchy modeling
- Real-time dashboards and analytics
- Live operation visualizations

---

## Background

Originally developed as part of a research dissertation on **Ubuntu-Driven Multi-Agent AI Systems for Organisational IT Departments** at Richfield Graduate Institute of Technology (November 2025).

**Researcher:** Craig Vraagom

---

## License

Research and personal project. See documentation for academic citation requirements.
