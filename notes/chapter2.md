# Chapter 2: Shared State (`state.py`)

**File Location**

```
backend/app/graph/state.py
```

---

# Purpose

The **Shared State** is the heart of the LangGraph workflow.

Every agent (Supervisor, Researcher, Writer, Reviewer, etc.) shares the same state.

Instead of manually passing variables between agents, LangGraph automatically passes this shared state from one node to another.

Think of it as a **shared notebook** where every agent can:

- Read information
- Update information
- Pass information to the next agent

---

# Workflow

```
                  Shared State
                       │
      ┌────────────────┼────────────────┐
      ▼                ▼                ▼
 Supervisor       Researcher        Reviewer
      │                │                │
      └────────────────┼────────────────┘
                       │
               Updated Shared State
```

Every node receives the same state object.

---

# Code

```python
from typing import TypedDict, Annotated
import operator

class AgentState(TypedDict):
    task: str
    messages: Annotated[list[str], operator.add]
    next_agent: str
    iteration_count: int
```

---

# Imports

```python
from typing import TypedDict, Annotated
```

### Purpose

Imports Python typing utilities.

They help us define the structure of the shared state.

---

## TypedDict

`TypedDict` allows us to define a dictionary with fixed keys and value types.

Without `TypedDict`

```python
state = {}
```

Python has no idea what keys exist.

With `TypedDict`

```python
class AgentState(TypedDict):
    task: str
```

Python knows

- task exists
- task is a string

This improves:

- Autocomplete
- Error checking
- Readability

---

# Why not use a normal dictionary?

Normal dictionary

```python
state = {}
```

Possible mistakes

```python
state["tas"] = "Research AI"
```

Notice

```
tas
```

instead of

```
task
```

Python accepts it.

No error.

With `TypedDict`

```python
state["tas"]
```

Your IDE immediately warns you.

---

# Annotated

```python
from typing import Annotated
```

Purpose

Adds metadata to a type.

LangGraph uses this metadata to know **how state should be updated**.

Example

```python
messages:
Annotated[list[str], operator.add]
```

This tells LangGraph

```
messages is a list

↓

Whenever it is updated

↓

Use operator.add
```

---

# operator

```python
import operator
```

Python's built-in module for common operations.

Example

Instead of

```python
a + b
```

we can write

```python
operator.add(a, b)
```

Example

```python
operator.add(
["A"],
["B"]
)
```

Result

```python
["A", "B"]
```

---

# AgentState

```python
class AgentState(TypedDict):
```

Defines the complete shared state.

Think of it as a blueprint.

Every workflow execution creates an object like

```python
{
    "task": "...",
    "messages": [...],
    "next_agent": "...",
    "iteration_count": 0
}
```

---

# State Structure

```
AgentState

│

├── task

├── messages

├── next_agent

└── iteration_count
```

Every node reads and updates this object.

---

# Field 1

```python
task: str
```

Purpose

Stores the user's task.

Example

```python
{
    "task":
    "Research LangGraph multi-agent patterns"
}
```

Every node can access it.

Example

Supervisor

```python
state["task"]
```

Researcher

```python
state["task"]
```

Reviewer

```python
state["task"]
```

All agents receive the same task.

---

# Field 2

```python
messages:
Annotated[list[str], operator.add]
```

Purpose

Stores the conversation history between agents.

Initially

```python
[]
```

After Supervisor

```python
[
"Supervisor routing to researcher"
]
```

After Researcher

```python
[
"Supervisor routing to researcher",
"Research completed"
]
```

Messages continue growing as the workflow progresses.

---

# Why use Annotated?

Without it

Each update would overwrite previous messages.

Example

Current

```python
[
"Research Complete"
]
```

Researcher returns

```python
[
"Draft Complete"
]
```

Result

```python
[
"Draft Complete"
]
```

Old message disappears.

---

With

```python
Annotated[list[str], operator.add]
```

LangGraph performs

```python
old_messages + new_messages
```

Result

```python
[
"Research Complete",
"Draft Complete"
]
```

Nothing is lost.

---

# How operator.add Works

Suppose

Current messages

```python
[
"Supervisor routed"
]
```

Researcher returns

```python
[
"Research completed"
]
```

LangGraph internally performs

```python
operator.add(
["Supervisor routed"],
["Research completed"]
)
```

Result

```python
[
"Supervisor routed",
"Research completed"
]
```

This acts as a reducer.

---

# Field 3

```python
next_agent: str
```

Purpose

Stores which agent should execute next.

Possible values

```
supervisor

researcher

writer

reviewer

END
```

Example

```python
{
    "next_agent":
    "researcher"
}
```

The routing function reads this value and decides where the workflow should go.

---

# Field 4

```python
iteration_count: int
```

Purpose

Keeps track of how many workflow cycles have been completed.

Initial value

```
0
```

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

Supervisor
```

Each loop increases

```
iteration_count
```

Eventually

```
iteration_count >= maximum
```

Workflow stops.

---

# Why is iteration_count Important?

Imagine we forget this variable.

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

Supervisor

↓

Researcher

↓

Forever...
```

The graph never ends.

With

```
iteration_count
```

The Supervisor can stop execution after a fixed number of loops.

---

# Example State

Beginning

```python
{
    "task":
    "Research LangGraph",

    "messages": [],

    "next_agent":
    "supervisor",

    "iteration_count": 0
}
```

---

After Supervisor

```python
{
    "task":
    "Research LangGraph",

    "messages":
    [
        "Supervisor routing to researcher"
    ],

    "next_agent":
    "researcher",

    "iteration_count": 1
}
```

---

After Researcher

```python
{
    "task":
    "Research LangGraph",

    "messages":
    [
        "Supervisor routing to researcher",

        "Researcher completed research"
    ],

    "next_agent":
    "supervisor",

    "iteration_count": 1
}
```

---

# State Evolution

```
Initial State

↓

Supervisor

↓

Update Messages

↓

Researcher

↓

Append Messages

↓

Supervisor

↓

Increase Iteration Count

↓

END
```

---

# Memory Representation

```
+-----------------------------------------+
|              AgentState                 |
+-----------------------------------------+
| task                                    |
| "Research LangGraph"                    |
+-----------------------------------------+
| messages                                |
| • Supervisor routed                     |
| • Research completed                    |
+-----------------------------------------+
| next_agent                              |
| researcher                              |
+-----------------------------------------+
| iteration_count                         |
| 1                                       |
+-----------------------------------------+
```

---

# Why Shared State?

Without shared state

```
Supervisor

(No idea what Researcher did)

↓

Researcher

(No idea what Supervisor decided)
```

Agents cannot collaborate.

With shared state

```
Supervisor

↓

Shared State

↓

Researcher

↓

Shared State

↓

Reviewer
```

Every node shares the same memory.

---

# Interview Questions

### What is AgentState?

AgentState is the shared memory of the LangGraph workflow. Every node receives it as input and returns updates to it.

---

### Why do we use TypedDict?

TypedDict defines a dictionary with fixed keys and value types, improving readability, type safety, and IDE support.

---

### What is Annotated?

Annotated adds metadata to a type. LangGraph uses this metadata to determine how updates should be merged.

---

### Why do we use operator.add?

operator.add tells LangGraph to append new messages to the existing list instead of replacing it.

---

### Why do we need next_agent?

next_agent tells the graph which node should execute next.

---

### Why do we need iteration_count?

iteration_count prevents infinite loops by allowing the Supervisor to stop the workflow after a certain number of iterations.

---

### What happens if we remove Annotated?

Every update to messages would overwrite the previous messages instead of appending them.

---

# Key Takeaways

- `AgentState` is the shared memory of the entire workflow.
- Every node reads from and writes to the same state.
- `TypedDict` defines the structure of the shared state.
- `Annotated` provides metadata used by LangGraph.
- `operator.add` appends new messages instead of replacing them.
- `task` stores the user's request.
- `messages` stores the workflow history.
- `next_agent` controls routing between agents.
- `iteration_count` prevents infinite loops.
- Shared state enables collaboration between multiple AI agents.