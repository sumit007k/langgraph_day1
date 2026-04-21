# LangGraph – Detailed Explanation

## 1. What is LangGraph?

LangGraph is a framework for building LLM applications using a graph-based execution model.

Instead of:
LLM(input) → output

We build:
Controlled systems where LLM is just one component.

## 2. Why LangGraph?

LLMs are:
- Non-deterministic
- Sometimes wrong
- Hard to control

LangGraph helps you:
- Add structure
- Add control
- Add validation
- Add branching logic

## 3. Core Concepts

### State (Most Important)
State is a shared object that flows through the system.

Example:
- query
- context
- answer

State = Single source of truth

### Nodes
Nodes are functions.
Each node:
- Takes state as input
- Modifies it
- Returns updated state

### Edges
Edges define what runs next.

## 4. Execution Model

User Query
   ↓
[LLM Node]
   ↓
[Formatter Node]
   ↓
Final Output

## 5. Key Philosophy

LLM is NOT the system  
LLM is a component inside the system  

## 6. Deterministic vs Non-Deterministic

- Retrieval → Deterministic
- Rules → Deterministic
- LLM → Non-deterministic

## 7. What You Are NOT Learning Today

- Agents
- Tool calling
- Memory systems

## 8. What Matters Today

- State flow
- Node execution
- Clean structure

LangGraph = State Machine for LLM Systems
