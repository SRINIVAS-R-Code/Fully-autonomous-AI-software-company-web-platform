# AutoForge AI — Agent Prompts & Tuning Guide

## Overview

This document explains how each AI agent is configured and how to tune their behavior.

---

## 🔍 Analyst Agent

**File**: `backend/app/agents/analyst.py`

### Effective Prompt Patterns
- Give it structured input: description + budget + timeline + target users
- Ask for numbered sections in `expected_output`
- Include "identify risks" in the goal to catch edge cases

### Tips for Better Output
```
- Add domain context: "for an Indian market" or "for B2B SaaS"
- Specify output format: "respond in markdown with headers"
- Constrain scope: "focus on MVP features only, not future vision"
```

---

## 🏗️ Architect Agent

**File**: `backend/app/agents/architect.py`

### Mermaid Diagram Format
The architect is instructed to always produce:
```mermaid
graph TD
    A[Component] --> B[Component]
```

### Effective Prompt Patterns
- Mention budget constraints — it changes tech choices (e.g. low budget → simpler stack)
- Include "justify each tech choice" to get reasoning
- Ask for "API endpoint examples" to get concrete design

### Recommended Models for Architecture
- `qwen2.5-coder:7b` — best for code/architecture tasks
- `deepseek-coder:6.7b` — strong at system design

---

## 📅 Planner Agent

**File**: `backend/app/agents/planner.py`

### Effective Prompt Patterns
- Provide the architecture output as context (already done via `context=[]`)
- Ask for "1-week sprint breakdown" for granular plans
- Include "identify critical path" for dependency mapping

---

## 🤖 Supervisor Agent

**File**: `backend/app/agents/supervisor.py`

### Proposal Structure
The supervisor is instructed to produce:
1. Executive Summary
2. Scope & Deliverables
3. Tech Stack
4. Cost Breakdown (INR)
5. Timeline
6. Why AutoForge AI
7. Next Steps

### Cost Estimation Ranges (INR)

| Budget Level | Range | Timeline |
|-------------|-------|----------|
| Low | ₹25,000 – ₹75,000 | 4 weeks |
| Medium | ₹75,000 – ₹2,00,000 | 8 weeks |
| High | ₹2,00,000 – ₹8,00,000 | 16 weeks |
| Enterprise | ₹8,00,000 – ₹25,00,000 | 24 weeks |

---

## 🔄 Changing the LLM Model

In `.env`:
```env
OLLAMA_MODEL=ollama/qwen2.5-coder:7b
```

Supported models:
- `ollama/llama3.1` — General purpose, good balance
- `ollama/qwen2.5-coder:7b` — **Recommended** for tech projects
- `ollama/mistral` — Fastest responses
- `ollama/deepseek-coder:6.7b` — Best for code-heavy analysis

---

## 🛠️ Adding New Agents

1. Create `backend/app/agents/your_agent.py` following the existing pattern
2. Import and instantiate in `software_factory_crew.py`
3. Create a new `Task` with `context=[...]` from prior tasks
4. Add to the `Crew(agents=[...], tasks=[...])`

Example agent roles to add:
- `SecurityAuditor` — identifies security vulnerabilities in the architecture
- `CodeGenerator` — generates boilerplate code for the project
- `TestEngineer` — writes test cases and QA plans
- `DevOpsEngineer` — CI/CD pipeline and infrastructure as code
