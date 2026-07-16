# Chapter 3: Supervisor Node (`supervisor.py`)

**File Location**

```
backend/app/graph/supervisor.py
```

---

# Purpose

The **Supervisor Node** is the **brain** of the entire multi-agent system.

It is responsible for deciding:

- Which agent should execute next.
- Whether the workflow should continue.
- Whether the workflow should stop.

The Supervisor **does not perform research or writing itself**. Instead, it manages and coordinates the other agents.

Think of it like a **project manager** in a software company.

```
Project Manager

↓

Assign Task

↓

Developer

↓

Tester

↓

Review

↓

Finish
```

Similarly,

```
Supervisor

↓

Researcher

↓

Writer

↓

Reviewer

↓

END
```

---

# Code

```python
from app.graph.state import AgentState

def supervisor_node(state: AgentState) -> dict:
    print(f"[Supervisor] iteration {state['iteration_count']}, task: {state['task']}")

    if state["iteration_count"] >= 2:
        return {
            "next_agent": "END",
            "iteration_count": state["iteration_count"] + 1
        }

    return {
        "next_agent": "researcher",
        "iteration_count": state["iteration_count"] + 1,
        "messages": [
            f"Supervisor routing to researcher (iteration {state['iteration_count']})"
        ],
    }
```

---

# Import

```python
from app.graph.state import AgentState
```

## Purpose

Imports the shared state.

Every node in LangGraph receives the same state object.

Without importing `AgentState`, Python would not know the structure of the workflow state.

---

# Function Definition

```python
def supervisor_node(state: AgentState) -> dict:
```

## Purpose

Defines a LangGraph node.

Every node in LangGraph

- Receives the current state
- Processes it
- Returns updates

Input

```
Current State
```

Output

```
Dictionary containing updated fields
```

---

# Why does the function return a dictionary?

Notice that the function **does not return the entire state**.

Instead, it returns only the values that changed.

Example

Current State

```python
{
    "task":"Research AI",
    "messages":[],
    "next_agent":"supervisor",
    "iteration_count":0
}
```

Supervisor returns

```python
{
    "next_agent":"researcher",
    "iteration_count":1
}
```

LangGraph automatically merges these updates into the existing state.

---

# Current State Flow

```
Current State

↓

Supervisor

↓

Updated Fields

↓

LangGraph merges them

↓

New State
```

---

# Logging

```python
print(
    f"[Supervisor] iteration {state['iteration_count']}, task: {state['task']}"
)
```

## Purpose

Displays the current execution status.

Example Output

```
[Supervisor] iteration 0, task: Research LangGraph
```

This helps during debugging.

It shows

- Current node
- Current iteration
- Current task

---

# Accessing State

Notice

```python
state["iteration_count"]
```

instead of

```python
state.iteration_count
```

Why?

Because `AgentState` is a **TypedDict**.

It behaves like a normal Python dictionary.

Example

```python
state["task"]
```

returns

```
Research LangGraph
```

---

# Stopping Condition

```python
if state["iteration_count"] >= 2:
```

## Purpose

Checks whether the workflow has executed enough times.

If

```
iteration_count

>=

2
```

the workflow stops.

---

# Why do we need this?

Without it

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

The graph would never end.

---

# Returning END

```python
return {
    "next_agent":"END",
    "iteration_count":
    state["iteration_count"]+1
}
```

## Purpose

Tells LangGraph

```
Stop execution.
```

`END` is a special value recognized by LangGraph.

Workflow

```
Supervisor

↓

END

↓

Workflow Finished
```

---

# Why increment iteration_count before ending?

Suppose

Current

```
2
```

Return

```
3
```

The final state accurately records how many times the Supervisor executed.

---

# Normal Routing

If

```
iteration_count < 2
```

Supervisor continues the workflow.

```python
return {
    "next_agent":"researcher",
    "iteration_count":
    state["iteration_count"]+1,

    "messages":[
        ...
    ]
}
```

---

# next_agent

```python
"next_agent":"researcher"
```

Purpose

Tells LangGraph

```
Execute Researcher next.
```

Later

This could become

```
Writer

Reviewer

Coder

Critic

Planner
```

The Supervisor decides dynamically.

---

# iteration_count

```python
"iteration_count":
state["iteration_count"]+1
```

Purpose

Increases the loop counter.

Example

Before

```
0
```

After

```
1
```

Then

```
2
```

Eventually

```
END
```

---

# messages

```python
"messages":[
f"Supervisor routing to researcher (iteration {state['iteration_count']})"
]
```

Purpose

Adds a new message to the workflow history.

Returned value

```python
[
"Supervisor routing to researcher (iteration 0)"
]
```

Because

```python
messages:
Annotated[
list[str],
operator.add
]
```

LangGraph automatically appends it.

Example

Current

```python
[
"Research completed"
]
```

Supervisor returns

```python
[
"Routing to reviewer"
]
```

Result

```python
[
"Research completed",
"Routing to reviewer"
]
```

---

# Why doesn't the old message disappear?

Because

```python
operator.add
```

acts as a reducer.

Internally

```python
old_messages

+

new_messages
```

Example

```python
[
"Research completed"
]
+
[
"Writer started"
]
```

Result

```python
[
"Research completed",
"Writer started"
]
```

---

# Complete Execution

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

Supervisor Executes

↓

Print

```
Iteration 0
```

↓

Returns

```python
{
    "next_agent":"researcher",

    "iteration_count":1,

    "messages":[
        "Supervisor routing to researcher (iteration 0)"
    ]
}
```

↓

LangGraph merges updates

↓

Researcher executes

---

# State Evolution

### Initial

```python
{
    "task":"Research LangGraph",

    "messages":[],

    "next_agent":"supervisor",

    "iteration_count":0
}
```

---

### After First Supervisor

```python
{
    "task":"Research LangGraph",

    "messages":[
        "Supervisor routing to researcher (iteration 0)"
    ],

    "next_agent":"researcher",

    "iteration_count":1
}
```

---

### After Second Supervisor

```python
{
    "task":"Research LangGraph",

    "messages":[
        "Supervisor routing to researcher (iteration 0)",
        "Supervisor routing to researcher (iteration 1)"
    ],

    "next_agent":"researcher",

    "iteration_count":2
}
```

---

### Final Supervisor

```python
{
    "next_agent":"END",

    "iteration_count":3
}
```

Workflow Stops.

---

# Execution Flow Diagram

```
             Supervisor

                  │

                  ▼

      Check iteration_count

          │             │

          ▼             ▼

      >= 2 ?          < 2 ?

      │                 │

      ▼                 ▼

     END         Route to Researcher

                        │

                        ▼

                Update Messages

                        │

                        ▼

                  Increase Count
```

---

# Real Project Version

Right now

```
Supervisor

↓

Hardcoded

↓

Researcher
```

Later

```
Supervisor

↓

Groq LLM

↓

Reads Task

↓

Analyzes State

↓

Chooses Next Agent

↓

Researcher

Writer

Reviewer

END
```

The hardcoded logic will eventually be replaced by an LLM that makes intelligent routing decisions.

---

# Interview Questions

### What is the Supervisor Node?

The Supervisor Node acts as the controller of the workflow. It decides which agent should execute next based on the current shared state.

---

### Why does the Supervisor not perform research?

Its responsibility is orchestration, not task execution. Specialized agents perform the actual work.

---

### Why does the function return only a dictionary?

LangGraph automatically merges the returned dictionary with the existing shared state. Nodes only return the fields they want to update.

---

### Why do we use iteration_count?

It prevents infinite loops by allowing the Supervisor to stop the workflow after a predefined number of iterations.

---

### What does next_agent represent?

It specifies which node LangGraph should execute next.

Examples:

- `"researcher"`
- `"writer"`
- `"reviewer"`
- `"END"`

---

### Why do we store messages?

Messages maintain the history of actions performed by different agents, allowing future agents to understand previous work.

---

### How will this change in the final project?

The hardcoded routing logic will be replaced by an LLM (such as Groq's Llama model), enabling dynamic decision-making based on the task and workflow state.

---

# Key Takeaways

- The Supervisor is the **controller** of the workflow.
- It receives the current shared state and returns only the updated fields.
- `next_agent` determines which node executes next.
- `iteration_count` prevents infinite execution.
- Messages are automatically appended using `operator.add`.
- The Supervisor does not perform work itself—it delegates tasks to specialized agents.
- In the production version, routing decisions will be made by an LLM instead of hardcoded logic.