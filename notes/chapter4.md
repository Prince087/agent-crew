# Chapter 4: Building the LangGraph Workflow (`graph.py`)

**File Location**

```
backend/app/graph/graph.py
```

---

# Purpose

The `graph.py` file is the **heart of the LangGraph application**.

It defines:

- What agents (nodes) exist.
- How these agents are connected.
- Which agent executes first.
- How the next agent is selected.
- When the workflow should stop.

Think of this file as the **blueprint** or **roadmap** of the multi-agent system.

Without this file, LangGraph has no idea how agents should communicate.

---

# Workflow Overview

```
                  START
                     │
                     ▼
              Supervisor
                   │
                   │
        route_after_supervisor()
             │               │
             ▼               ▼
      Researcher            END
             │
             ▼
        Supervisor
```

The workflow keeps looping between the Supervisor and Researcher until the Supervisor decides to stop.

---

# Complete Code

```python
from langgraph.graph import StateGraph, END
from app.graph.state import AgentState
from app.graph.supervisor import supervisor_node

def researcher_stub(state: AgentState) -> dict:
    print("[Researcher] pretending to research...")
    return {"messages": ["Researcher did stub work"]}

def route_after_supervisor(state: AgentState) -> str:
    return END if state["next_agent"] == "END" else "researcher"

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("researcher", researcher_stub)

    graph.set_entry_point("supervisor")

    graph.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {
            "researcher": "researcher",
            END: END,
        },
    )

    graph.add_edge("researcher", "supervisor")

    return graph.compile()
```

---

# Import Statements

```python
from langgraph.graph import StateGraph, END
```

## StateGraph

`StateGraph` is the main class provided by LangGraph.

It is used to create a workflow where multiple nodes share the same state.

Think of it as an empty flowchart.

Initially

```
Graph

(No Nodes)

(No Connections)
```

Later we add

- Nodes
- Edges
- Conditional Routing
- Looping Logic

---

## END

`END` is a predefined constant in LangGraph.

It tells LangGraph

```
Workflow Finished
```

Instead of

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

we get

```
Supervisor

↓

END

↓

Stop Execution
```

---

# Importing AgentState

```python
from app.graph.state import AgentState
```

Purpose

Imports the shared state definition.

Every node will receive an object of type

```
AgentState
```

---

# Importing Supervisor

```python
from app.graph.supervisor import supervisor_node
```

Purpose

Imports the Supervisor Node.

Later, this node will be added to the graph.

---

# Researcher Stub

```python
def researcher_stub(state: AgentState) -> dict:
```

## Purpose

This is a temporary implementation of the Researcher agent.

It is called a **Stub**.

A stub is a placeholder function that simulates future functionality.

---

# Why use a Stub?

Instead of building the complete Research Agent immediately,

we first verify that

- Graph works
- Routing works
- State updates correctly
- Loop executes correctly

Later this function will call

- Groq
- OpenAI
- Search APIs
- Tools

---

# Logging

```python
print("[Researcher] pretending to research...")
```

Purpose

Displays

```
[Researcher] pretending to research...
```

This confirms that the workflow actually reached the Researcher node.

---

# Returning Messages

```python
return {
    "messages":
    [
        "Researcher did stub work"
    ]
}
```

Purpose

Adds a message to the shared state.

Because

```python
messages:
Annotated[list[str], operator.add]
```

LangGraph appends the message.

Example

Before

```python
[
"Supervisor routed"
]
```

After

```python
[
"Supervisor routed",
"Researcher did stub work"
]
```

---

# route_after_supervisor()

```python
def route_after_supervisor(state: AgentState) -> str:
```

Purpose

This function decides **which node should execute after the Supervisor**.

It is called a **Routing Function**.

Instead of always following a fixed path,

the next node depends on the shared state.

---

# Routing Logic

```python
return END if state["next_agent"] == "END" else "researcher"
```

This is Python's ternary operator.

Equivalent to

```python
if state["next_agent"] == "END":
    return END
else:
    return "researcher"
```

---

# How Routing Works

Current State

```python
{
    "next_agent":"researcher"
}
```

↓

Routing Function

↓

Returns

```
researcher
```

↓

Graph executes

```
Researcher
```

---

If

```python
{
    "next_agent":"END"
}
```

↓

Routing Function

↓

Returns

```
END
```

↓

Workflow Stops

---

# build_graph()

```python
def build_graph():
```

Purpose

Creates the complete LangGraph workflow.

This function

- Creates the graph
- Registers nodes
- Connects nodes
- Adds routing rules
- Compiles the workflow

---

# Creating the Graph

```python
graph = StateGraph(AgentState)
```

Purpose

Creates a graph using

```
AgentState
```

Every node will share this state.

Initially

```
Graph

(No Nodes)

(No Connections)
```

---

# Adding Nodes

```python
graph.add_node(
    "supervisor",
    supervisor_node
)
```

Registers

```
Supervisor
```

Syntax

```python
add_node(
Node Name,
Function
)
```

Node Name

```
supervisor
```

Function

```
supervisor_node()
```

---

Adding another node

```python
graph.add_node(
    "researcher",
    researcher_stub
)
```

Registers the Researcher.

Now the graph contains

```
Supervisor

Researcher
```

---

# Setting the Entry Point

```python
graph.set_entry_point(
    "supervisor"
)
```

Purpose

Defines the first node that executes.

Workflow always starts from

```
Supervisor
```

Execution

```
START

↓

Supervisor
```

---

# Conditional Routing

```python
graph.add_conditional_edges(
    "supervisor",
    route_after_supervisor,
    {
        "researcher":"researcher",
        END:END
    }
)
```

This is one of the most powerful features of LangGraph.

Instead of always following the same path,

the graph checks the current state.

---

## Parameter 1

```python
"supervisor"
```

Current node.

---

## Parameter 2

```python
route_after_supervisor
```

Routing function.

It returns either

```
researcher
```

or

```
END
```

---

## Parameter 3

```python
{
    "researcher":"researcher",

    END:END
}
```

Routing table.

Meaning

If

```
route_after_supervisor()

↓

returns "researcher"

↓

Go to Researcher
```

If

```
returns END

↓

Stop Graph
```

---

# Flow

```
Supervisor

↓

route_after_supervisor()

↓

Returns ?

│                 │

Researcher       END

│                 │

▼                 ▼

Researcher      Stop
```

---

# Creating the Loop

```python
graph.add_edge(
    "researcher",
    "supervisor"
)
```

This is the most important line in the graph.

Without it

```
Supervisor

↓

Researcher

↓

STOP
```

With it

```
Supervisor

↓

Researcher

↓

Supervisor

↓

Researcher

↓

Supervisor
```

The workflow becomes cyclic.

---

# Why Do We Need Loops?

Real AI agents often need multiple attempts.

Example

```
Supervisor

↓

Writer

↓

Reviewer

↓

Rejected

↓

Writer Again

↓

Reviewer

↓

Approved
```

Without loops,

multi-agent collaboration is impossible.

---

# Compiling the Graph

```python
return graph.compile()
```

Purpose

Converts the graph definition into an executable workflow.

Before compile

```
Blueprint
```

After compile

```
Runnable Workflow
```

The compiled graph exposes methods like

```python
graph.invoke()
```

Later you'll also use

```python
graph.stream()

graph.astream()

graph.get_state()
```

---

# Complete Execution Flow

Initial State

```python
{
    "task":"Research LangGraph",

    "messages":[],

    "next_agent":"supervisor",

    "iteration_count":0
}
```

↓

START

↓

Supervisor

↓

Returns

```python
{
    "next_agent":"researcher"
}
```

↓

Routing Function

↓

Researcher

↓

Returns

```python
{
    "messages":
    [
        "Researcher did stub work"
    ]
}
```

↓

Loop

↓

Supervisor

↓

Iteration = 2

↓

Returns

```python
{
    "next_agent":"END"
}
```

↓

END

↓

Workflow Finished

---

# Complete Workflow Diagram

```
                START
                  │
                  ▼
         +----------------+
         |  Supervisor    |
         +----------------+
                  │
                  │
     route_after_supervisor()
                  │
         ┌────────┴────────┐
         ▼                 ▼
+----------------+       +------+
|  Researcher    |       | END  |
+----------------+       +------+
         │
         │
         ▼
   Supervisor
```

---

# Important LangGraph Methods

| Method | Purpose |
|----------|----------|
| `StateGraph()` | Creates a workflow graph |
| `add_node()` | Registers an agent/node |
| `set_entry_point()` | Defines the first node |
| `add_edge()` | Creates a fixed connection |
| `add_conditional_edges()` | Creates dynamic routing |
| `compile()` | Converts the graph into an executable workflow |

---

# Difference Between add_edge() and add_conditional_edges()

## add_edge()

Always follows the same path.

```
Supervisor

↓

Researcher
```

---

## add_conditional_edges()

Chooses the next node dynamically.

```
Supervisor

↓

Decision

│        │

▼        ▼

Writer   Reviewer
```

---

# Real Project Version

Current

```
Supervisor

↓

Researcher

↓

Supervisor

↓

END
```

Future

```
Supervisor

↓

Researcher

↓

Writer

↓

Reviewer

↓

Critic

↓

Human Approval

↓

Supervisor

↓

END
```

The graph will become much larger, but the same concepts apply.

---

# Interview Questions

### What is StateGraph?

StateGraph is LangGraph's primary class for building workflows where multiple nodes share and update a common state.

---

### What is a Node?

A node is an independent function or agent that receives the shared state, performs work, and returns updates.

---

### What is an Edge?

An edge defines the path between two nodes.

---

### What is Conditional Routing?

Conditional routing allows the graph to dynamically choose the next node based on the current state instead of following a fixed path.

---

### Why do we compile the graph?

The graph definition is only a blueprint. Calling `compile()` converts it into an executable workflow that supports methods like `invoke()` and `stream()`.

---

### Why do we use a Researcher Stub?

The stub is a temporary implementation that helps verify the workflow before integrating an actual LLM or external tools.

---

### Why is the loop important?

Loops allow agents to collaborate over multiple iterations. This is essential for scenarios such as review cycles, retries, or task refinement.

---

# Key Takeaways

- `graph.py` defines the complete workflow of the application.
- `StateGraph` creates a graph that uses a shared state.
- Nodes represent individual agents or tasks.
- `set_entry_point()` specifies where execution begins.
- `add_edge()` creates fixed transitions.
- `add_conditional_edges()` enables dynamic routing based on state.
- The Researcher Stub is a placeholder used to test the workflow.
- The edge from **Researcher → Supervisor** creates a cyclic workflow.
- `compile()` transforms the graph into an executable application.
- This architecture is scalable and can easily be extended with additional agents like Writer, Reviewer, Critic, and Human Approval.