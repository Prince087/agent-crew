# Chapter 10: Dynamic Routing and Building the LangGraph (`graph.py`)

## File Location

```
backend/app/graph/graph.py
```

---

# Purpose

In the previous version of our graph, the Supervisor always routed to the Researcher.

Example

```
Supervisor

↓

Researcher

↓

Supervisor

↓

Researcher

↓

END
```

This workflow is fixed.

Now our Supervisor is powered by an LLM.

Instead of hardcoding the next node,

the Supervisor stores its decision inside

```
state["next_agent"]
```

The graph simply reads that decision.

This makes the graph **dynamic**.

---

# Complete Code

```python
from langgraph.graph import StateGraph, END
from app.graph.state import AgentState
from app.graph.supervisor import supervisor_node

MAX_ITERATIONS = 6

def researcher_stub(state: AgentState) -> dict:
    print("[Researcher] pretending to research...")
    return {
        "messages": [
            "Researcher did stub work"
        ]
    }

def route_after_supervisor(state: AgentState) -> str:
    if (
        state["next_agent"] == "END"
        or
        state["iteration_count"] >= MAX_ITERATIONS
    ):
        return END

    return "researcher"

def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node(
        "supervisor",
        supervisor_node
    )

    graph.add_node(
        "researcher",
        researcher_stub
    )

    graph.set_entry_point(
        "supervisor"
    )

    graph.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {
            "researcher":"researcher",
            END:END,
        },
    )

    graph.add_edge(
        "researcher",
        "supervisor"
    )

    return graph.compile()
```

---

# Workflow Overview

```
                     START

                        │

                        ▼

                 Supervisor (LLM)

                        │

                        ▼

              route_after_supervisor()

              │                    │

              ▼                    ▼

        Researcher               END

              │

              ▼

          Supervisor
```

---

# Import Statements

```python
from langgraph.graph import StateGraph, END
```

Purpose

Imports

- StateGraph
- END node

These are the core classes used to build the workflow.

---

```python
from app.graph.state import AgentState
```

Imports

The shared workflow state.

Every node uses this state.

---

```python
from app.graph.supervisor import supervisor_node
```

Imports

Our LLM-powered Supervisor.

Instead of hardcoded routing,

this node now asks Groq.

---

# MAX_ITERATIONS

```python
MAX_ITERATIONS = 6
```

Purpose

Acts as a safety mechanism.

Imagine the LLM keeps selecting

```
Researcher

↓

Researcher

↓

Researcher

↓

Researcher
```

The graph would never stop.

Maximum iterations prevent this.

---

# Why is it Needed?

Without

```
MAX_ITERATIONS
```

Workflow

```
Supervisor

↓

Researcher

↓

Supervisor

↓

Researcher

↓

Forever
```

---

With

```
MAX_ITERATIONS

=

6
```

Execution

```
0

↓

1

↓

2

↓

3

↓

4

↓

5

↓

6

↓

END
```

---

# Researcher Stub

```python
def researcher_stub(state):
```

Purpose

Temporary implementation of

```
Research Agent
```

Currently

```
Print

↓

Return Message
```

Later

This node will

- Search the web
- Query APIs
- Retrieve documents
- Use vector databases
- Generate summaries

---

Current Implementation

```python
print(
"[Researcher] pretending to research..."
)
```

Console

```
Researcher pretending to research...
```

---

Returns

```python
{
"messages":[
"Researcher did stub work"
]
}
```

LangGraph appends this

to

```
state["messages"]
```

---

# route_after_supervisor()

One of the most important functions.

```python
def route_after_supervisor(state):
```

Purpose

Reads the shared state

and decides

which node executes next.

Notice

The graph itself

does not make decisions.

It simply follows

```
state["next_agent"]
```

---

# Routing Logic

```python
if state["next_agent"]=="END":
```

Meaning

Supervisor already decided

```
Task Complete
```

Stop the graph.

---

Second Condition

```python
state["iteration_count"] >= MAX_ITERATIONS
```

Safety stop.

Even if the LLM never returns END,

the workflow eventually stops.

---

Flow

```
Current State

↓

Read next_agent

↓

END ?

│

├── Yes

│      ↓

│     END

│

└── No

       ↓

Researcher
```

---

# Why Use Both Conditions?

Imagine

LLM Bug

```
Researcher

↓

Researcher

↓

Researcher

↓

Researcher

↓

Never END
```

MAX_ITERATIONS

prevents infinite execution.

---

# Creating the Graph

```python
graph = StateGraph(
AgentState
)
```

Creates

an empty graph

using

```
AgentState
```

Everything inside the graph

shares this state.

---

# Adding Nodes

Supervisor

```python
graph.add_node(
"supervisor",
supervisor_node
)
```

Registers

Supervisor.

---

Researcher

```python
graph.add_node(
"researcher",
researcher_stub
)
```

Registers

Researcher.

---

Graph

```
Supervisor

Researcher
```

---

# Entry Point

```python
graph.set_entry_point(
"supervisor"
)
```

Execution begins

here.

```
START

↓

Supervisor
```

---

# Conditional Routing

```python
graph.add_conditional_edges(...)
```

This is where

LangGraph becomes powerful.

Instead of

```
Supervisor

↓

Researcher
```

we get

```
Supervisor

↓

Decision

↓

Researcher

or

END
```

The Supervisor decides.

The graph only executes.

---

Routing Table

```python
{
"researcher":"researcher",

END:END
}
```

Meaning

If routing function returns

```
researcher
```

Go to

```
Researcher
```

If

returns

```
END
```

Stop execution.

---

# Fixed Edge

```python
graph.add_edge(
"researcher",
"supervisor"
)
```

Creates

```
Researcher

↓

Supervisor
```

Loop.

Without this edge

the graph ends

after Researcher.

---

# Graph Compilation

```python
return graph.compile()
```

Purpose

Converts

```
Blueprint

↓

Executable Workflow
```

Now

```
invoke()

stream()

astream()
```

can execute it.

---

# Complete Execution

```
Initial State

↓

Supervisor

↓

Groq

↓

Decision

↓

Researcher

↓

Research

↓

Supervisor

↓

Groq

↓

Decision

↓

END
```

---

# Internal Architecture

```
              Shared State

                    │

                    ▼

             Supervisor (LLM)

                    │

                    ▼

      route_after_supervisor()

        │                     │

        ▼                     ▼

 Researcher                 END

        │

        ▼

   Update Messages

        │

        ▼

     Supervisor
```

---

# Why is this Better?

Old Graph

```
if

↓

Researcher

↓

END
```

New Graph

```
LLM

↓

Think

↓

Choose

↓

Graph Executes
```

The graph no longer controls

the workflow.

The LLM does.

---

# Future Expansion

Current

```
Supervisor

↓

Researcher

↓

END
```

Future

```
Supervisor

↓

Researcher

↓

Coder

↓

Critic

↓

Researcher

↓

END
```

Notice

Only

```
route_after_supervisor()

+

Routing Table
```

need to expand.

The architecture stays the same.

---

# Interview Questions

### Why do we use `MAX_ITERATIONS`?

To prevent infinite loops if the LLM repeatedly selects agents without ever returning `END`.

---

### What is the purpose of `route_after_supervisor()`?

It reads the shared state and decides which node should execute next based on the Supervisor's decision.

---

### Why do we use `add_conditional_edges()`?

It enables dynamic routing. Instead of following a fixed path, the next node depends on the current state.

---

### Why does the graph still need routing if the LLM already made a decision?

The LLM only updates the shared state (`next_agent`). LangGraph uses the routing function to translate that decision into the next executable node.

---

### Why is the Researcher currently a stub?

The project is being built incrementally. The stub allows us to verify the graph architecture before integrating real search tools or external APIs.

---

### What will change when more agents are added?

We'll register additional nodes (e.g., `coder`, `critic`) and extend the routing table. The overall architecture remains unchanged.

---

# Key Takeaways

- The graph is now **dynamic**, not hardcoded.
- The Supervisor (LLM) decides the next agent by updating `next_agent`.
- `route_after_supervisor()` interprets that decision and routes execution.
- `MAX_ITERATIONS` prevents infinite execution loops.
- `add_conditional_edges()` is the core mechanism for AI-driven routing.
- The Researcher is currently a placeholder but will later perform real tasks.
- The graph can be easily extended with additional agents like `coder`, `critic`, or `planner`.