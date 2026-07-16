# Chapter 7: Core LangGraph Concepts

## Purpose

Before adding real AI agents (LLMs), tools, memory, or human approval, it's important to understand the core concepts of LangGraph.

Everything in LangGraph is built around these concepts:

- State
- Node
- Edge
- Conditional Edge
- Entry Point
- END Node
- Graph Compilation
- Graph Execution

If you understand these concepts, you can build workflows of any complexity.

---

# What is LangGraph?

LangGraph is a framework for building **stateful AI workflows**.

Unlike traditional LangChain chains, LangGraph allows:

- Loops
- Conditional execution
- Multiple agents
- Shared memory
- Human approval
- Persistent checkpoints

Think of it as a workflow engine for AI.

---

# Traditional LLM

```
User

↓

Prompt

↓

LLM

↓

Response
```

Only one step.

---

# LangGraph Workflow

```
User

↓

Supervisor

↓

Researcher

↓

Writer

↓

Reviewer

↓

Supervisor

↓

Final Answer
```

Multiple intelligent steps.

---

# Core Components

A LangGraph application consists of

```
State

+

Nodes

+

Edges

+

Routing

+

Execution Engine
```

---

# 1. State

State is the shared memory of the workflow.

Every node reads from it.

Every node writes to it.

Example

```python
{
    "task": "...",
    "messages": [],
    "next_agent": "...",
    "iteration_count": 0
}
```

Think of it as a notebook passed between agents.

---

## State Flow

```
Supervisor

↓

State Updated

↓

Researcher

↓

State Updated

↓

Reviewer

↓

State Updated
```

State always contains the latest information.

---

# 2. Node

A node is simply a Python function.

Example

```python
def researcher(state):
    ...
```

Every node

- receives state
- performs work
- returns updates

General structure

```python
def node(state):

    ...

    return {
        ...
    }
```

---

## Node Lifecycle

```
Receive State

↓

Process

↓

Return Updates
```

---

# Types of Nodes

Current project

```
Supervisor

Researcher
```

Future

```
Planner

Researcher

Writer

Reviewer

Critic

Human Approval

Executor
```

Every one of these is just another node.

---

# 3. Edge

Edges connect nodes.

Example

```python
graph.add_edge(
    "researcher",
    "supervisor"
)
```

Meaning

```
Researcher

↓

Supervisor
```

Edges define the workflow.

---

# Fixed Edge

```
A

↓

B
```

Always follows the same path.

---

# 4. Conditional Edge

Instead of always following one path,

LangGraph can make decisions.

Example

```
Supervisor

↓

Decision

│

├── Researcher

├── Writer

└── END
```

Decision depends on the shared state.

---

Example

```python
graph.add_conditional_edges(...)
```

---

# Why Conditional Edges?

Imagine

```
Reviewer

↓

Good ?

│

├── Yes

│      ↓

│     END

│

└── No

       ↓

     Writer
```

Impossible using only fixed edges.

---

# 5. Entry Point

Every graph needs a starting node.

Example

```python
graph.set_entry_point(
    "supervisor"
)
```

Execution begins here.

```
START

↓

Supervisor
```

---

# 6. END Node

END is a special node.

It means

```
Workflow Finished
```

Instead of

```
A

↓

B

↓

C

↓

Forever
```

we get

```
A

↓

B

↓

END
```

---

# 7. Graph Compilation

Building the graph

```
Nodes

+

Edges

+

Routing
```

does not execute anything.

It only creates a blueprint.

```
Blueprint

↓

compile()

↓

Executable Graph
```

---

# 8. Graph Execution

Execution starts with

```python
graph.invoke(state)
```

Execution flow

```
State

↓

Node

↓

Merge Updates

↓

Routing

↓

Next Node

↓

END
```

---

# Graph Lifecycle

```
Create State

↓

Create Graph

↓

Register Nodes

↓

Register Edges

↓

Compile

↓

Invoke

↓

Execution

↓

Final State
```

---

# Data Flow

```
Current State

↓

Supervisor

↓

Updated State

↓

Researcher

↓

Updated State

↓

Supervisor

↓

END
```

Notice

The **state moves**, not the agents.

---

# Why State is Shared

Imagine every agent had its own memory.

```
Supervisor

↓

Task

Researcher

↓

No Task

Reviewer

↓

No Context
```

The workflow breaks.

Shared state solves this problem.

---

# Graph vs Tree

Traditional Chain

```
A

↓

B

↓

C
```

Tree

```
        A

      /   \

     B     C
```

Graph

```
A

↓

B

↓

C

↓

A
```

Graphs allow loops.

That is why LangGraph exists.

---

# Why LangGraph Instead of LangChain Chains?

LangChain Chains

```
Prompt

↓

LLM

↓

Output
```

LangGraph

```
Prompt

↓

Planner

↓

Research

↓

Write

↓

Review

↓

Retry

↓

Finish
```

LangGraph supports complex workflows.

---

# Real Multi-Agent Example

```
User

↓

Supervisor

↓

Planner

↓

Researcher

↓

Writer

↓

Reviewer

↓

Approved?

│

├── Yes

│     ↓

│    END

│

└── No

      ↓

   Writer Again
```

This is impossible using simple chains.

---

# How Our Current Project Works

```
Initial State

↓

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

Very simple,

but it demonstrates

- Shared State
- Nodes
- Edges
- Conditional Routing
- Looping

which are the foundations of LangGraph.

---

# Interview Questions

### What is LangGraph?

LangGraph is a framework for building stateful AI workflows with multiple agents, shared memory, loops, and conditional routing.

---

### What is a Node?

A node is a Python function that receives the shared state, performs work, and returns updates.

---

### What is State?

State is the shared memory of the workflow that is passed between every node.

---

### What is an Edge?

An edge defines how one node connects to another.

---

### What is a Conditional Edge?

A conditional edge dynamically selects the next node based on the current state.

---

### What is the Entry Point?

The entry point specifies the first node executed when the graph starts.

---

### Why do we compile the graph?

Compilation converts the workflow definition into an executable graph.

---

### What is the END node?

END is a predefined LangGraph constant that terminates the workflow.

---

### Why is LangGraph better than simple chains?

LangGraph supports loops, conditional execution, shared memory, multiple agents, checkpoints, and human-in-the-loop interactions, making it suitable for complex AI systems.

---

# Key Takeaways

- LangGraph is a workflow engine for AI applications.
- State acts as shared memory across all agents.
- Nodes are Python functions that perform work.
- Edges connect nodes in the workflow.
- Conditional edges allow dynamic decision-making.
- Every graph has one entry point.
- The END node stops execution.
- `compile()` creates an executable graph.
- `invoke()` starts execution.
- Loops are what make LangGraph powerful for building real multi-agent systems.