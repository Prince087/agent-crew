# Chapter 13: MemorySaver & Persistent Checkpointing in LangGraph

## Purpose

Until now, our LangGraph executes from **START → END** every time a request is received.

Once execution finishes,

all information is lost.

For example,

```
User:
Research LangGraph

↓

Supervisor

↓

Researcher

↓

END

↓

Program Ends
```

If the user comes back later and says

> Continue the research.

The graph has forgotten everything.

This is called a **stateless workflow**.

To build production AI agents, we need memory.

That is where **MemorySaver** and **Checkpointing** come in.

---

# What is Checkpointing?

Checkpointing means **saving the graph's state while it is executing**.

Instead of starting from scratch every time,

LangGraph can continue from where it stopped.

Think of it like a video game.

Without saving,

```
Level 1

↓

Level 2

↓

Power Failure

↓

Start Again
```

With checkpoints,

```
Level 1

↓

Save

↓

Level 2

↓

Power Failure

↓

Resume from Save
```

LangGraph works the same way.

---

# Stateless Workflow

Current Project

```
Request

↓

Graph

↓

END

↓

Memory Deleted
```

Every request starts from zero.

---

# Stateful Workflow

```
Request

↓

Checkpoint Saved

↓

Graph

↓

Checkpoint Updated

↓

END

↓

Resume Later
```

The graph remembers everything.

---

# Why Do AI Agents Need Memory?

Imagine an AI Research Assistant.

Conversation

```
User:

Research LangGraph.

↓

Research Completed.

↓

User:

Now summarize it.
```

Without memory,

the AI doesn't know

what was researched.

With memory,

it already has the previous state.

---

# What Gets Saved?

LangGraph saves the **entire shared state**.

Example

```python
{
    "task":"Research LangGraph",

    "messages":[
        "...",
        "..."
    ],

    "next_agent":"critic",

    "iteration_count":3
}
```

Everything is stored.

---

# MemorySaver

LangGraph provides

```python
MemorySaver
```

Purpose

Stores checkpoints in memory.

Useful for

- Development
- Testing
- Learning

Example

```python
from langgraph.checkpoint.memory import MemorySaver

memory = MemorySaver()
```

---

# Compiling with Memory

Instead of

```python
graph.compile()
```

we write

```python
graph.compile(
    checkpointer=memory
)
```

Now every graph execution

automatically stores checkpoints.

---

# Execution Flow

```
State

↓

Supervisor

↓

Checkpoint

↓

Researcher

↓

Checkpoint

↓

Critic

↓

Checkpoint

↓

END
```

Every node execution is saved.

---

# Thread ID

One important concept.

How does LangGraph know

which conversation belongs to which user?

It uses

```
Thread ID
```

Example

```
User A

↓

Thread

101
```

Another user

```
User B

↓

Thread

205
```

Each conversation has its own memory.

---

# Example

```python
config = {
    "configurable":{
        "thread_id":"user-123"
    }
}
```

When invoking

```python
graph.invoke(
    state,

    config=config
)
```

LangGraph stores checkpoints

under

```
user-123
```

---

# Why Thread IDs Matter

Without Thread ID

```
All Users

↓

Same Memory
```

Disaster.

One user could receive another user's context.

---

With Thread IDs

```
User A

↓

Memory A

----------------

User B

↓

Memory B

----------------

User C

↓

Memory C
```

Every conversation is isolated.

---

# Memory Lifecycle

```
Initial State

↓

Checkpoint 1

↓

Supervisor

↓

Checkpoint 2

↓

Researcher

↓

Checkpoint 3

↓

Critic

↓

Checkpoint 4

↓

END
```

---

# MemorySaver vs Database

MemorySaver

```
RAM

↓

Fast

↓

Temporary
```

If the server restarts,

everything is lost.

---

Database Checkpointer

```
SQLite

↓

Disk

↓

Persistent
```

Even after restarting,

memory remains.

---

# SQLite Checkpointer

Production applications usually use

```
SQLite

PostgreSQL

Redis

MongoDB
```

instead of MemorySaver.

Example

```
Graph

↓

SQLite

↓

Disk

↓

Resume Anytime
```

---

# Why Not Only Use RAM?

Imagine

```
Server Restart

↓

RAM Cleared

↓

All Conversations Lost
```

Databases solve this problem.

---

# Human-in-the-Loop

Checkpointing enables

Human Approval.

Example

```
Supervisor

↓

Researcher

↓

Checkpoint

↓

WAIT

↓

Human Approves

↓

Continue

↓

Critic

↓

END
```

Without checkpoints,

this would be impossible.

---

# Pause and Resume

Suppose

```
Research Complete

↓

Waiting for Approval

↓

Server Stops
```

Next day

```
Server Starts

↓

Load Checkpoint

↓

Continue
```

No work is lost.

---

# Production Architecture

```
                 User

                   │

                   ▼

               FastAPI

                   │

                   ▼

              LangGraph

                   │

         Checkpointer

                   │

        ┌──────────┴──────────┐

        ▼                     ▼

    MemorySaver           SQLite

 (Development)        (Production)

                   │

                   ▼

            Resume Workflow
```

---

# Advantages of Checkpointing

- Resume interrupted workflows
- Multi-turn conversations
- Human approval
- Long-running agents
- Fault tolerance
- Better debugging
- Persistent execution

---

# Real Example

Imagine generating a 100-page report.

```
Research

↓

Writing

↓

Power Failure
```

Without checkpoints

```
Start Again
```

With checkpoints

```
Resume Writing
```

Huge time savings.

---

# Memory vs Chat History

Many beginners confuse these.

Chat History

```
Stores Messages Only
```

Checkpoint

```
Stores Entire Graph State
```

Including

- task
- messages
- current node
- iteration count
- next agent
- intermediate variables

Checkpointing is much more powerful.

---

# Interview Questions

### What is checkpointing?

Checkpointing is the process of saving the graph's execution state so that execution can resume later instead of starting over.

---

### What is MemorySaver?

MemorySaver is LangGraph's in-memory checkpointing implementation used mainly for development and testing.

---

### Why is MemorySaver not suitable for production?

It stores data in RAM. If the application restarts, all checkpoints are lost.

---

### What is a Thread ID?

A Thread ID uniquely identifies a conversation or workflow execution, allowing LangGraph to maintain separate memory for different users.

---

### Why is checkpointing important?

Checkpointing enables workflow recovery, long-running tasks, human approval, and persistent conversations.

---

### What is the difference between chat history and checkpointing?

Chat history stores only conversation messages, whereas checkpointing stores the complete graph state, including routing information and intermediate variables.

---

### Which checkpointer is commonly used in production?

SQLite, PostgreSQL, Redis, or other persistent storage systems are commonly used because they survive server restarts.

---

# Key Takeaways

- Checkpointing saves the complete workflow state during execution.
- MemorySaver is an in-memory checkpointer suitable for development.
- Thread IDs isolate memory for different users or conversations.
- Persistent databases such as SQLite are preferred for production deployments.
- Checkpointing enables pause/resume functionality, human-in-the-loop workflows, and long-running AI agents.
- Unlike chat history, checkpointing preserves the entire execution context of the graph.