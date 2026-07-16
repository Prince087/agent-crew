# Chapter 9: LLM-Powered Supervisor (`supervisor.py`)

## File Location

```
backend/app/graph/supervisor.py
```

---

# Purpose

Previously, our Supervisor used hardcoded logic.

Example

```python
if iteration_count >= 2:
    next_agent = "END"
else:
    next_agent = "researcher"
```

This is not intelligent.

A real AI system should **analyze the task**, **understand the current progress**, and **decide which agent should execute next**.

Instead of us writing the logic manually,

we let an LLM (Large Language Model) make the decision.

The Supervisor now becomes an **AI Project Manager**.

---

# Hardcoded Supervisor

```
Task

↓

if statement

↓

Researcher

↓

END
```

---

# AI Supervisor

```
Task

↓

LLM

↓

Analyze Task

↓

Analyze Progress

↓

Choose Agent

↓

Return Decision
```

---

# Complete Code

```python
from langchain_groq import ChatGroq
from app.graph.state import AgentState
from app.graph.schemas import SupervisorDecision

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

structured_llm = llm.with_structured_output(
    SupervisorDecision
)

SUPERVISOR_PROMPT = """
You are a supervisor coordinating a team of agents to complete a task.

Task: {task}

Progress so far:
{messages}

Available agents:

- researcher: gathers information
- coder: writes code
- critic: reviews output

Decide which agent should act next,
or return END if the task is complete.

Do not call the same agent more than twice in a row.
"""

def supervisor_node(state: AgentState):

    messages_so_far = (
        "\n".join(state["messages"])
        if state["messages"]
        else "None yet."
    )

    prompt = SUPERVISOR_PROMPT.format(
        task=state["task"],
        messages=messages_so_far,
    )

    decision = structured_llm.invoke(prompt)

    print(
        f"[Supervisor] -> {decision.next_agent} | {decision.reasoning}"
    )

    return {
        "next_agent": decision.next_agent,
        "iteration_count": state["iteration_count"] + 1,
        "messages": [
            f"Supervisor: {decision.reasoning}"
        ],
    }
```

---

# Overall Workflow

```
Shared State

↓

Supervisor

↓

Create Prompt

↓

Groq LLM

↓

Structured Output

↓

Pydantic Validation

↓

Update State

↓

Next Agent
```

---

# Import ChatGroq

```python
from langchain_groq import ChatGroq
```

## Purpose

Imports LangChain's Groq integration.

Instead of directly calling Groq's REST API,

LangChain provides a simple interface.

Without LangChain

```
HTTP Request

↓

JSON

↓

Authentication

↓

Response Parsing
```

With LangChain

```python
ChatGroq(...)
```

Everything is handled automatically.

---

# Import AgentState

```python
from app.graph.state import AgentState
```

Purpose

Provides the shared workflow state.

Every Supervisor execution receives this state.

---

# Import SupervisorDecision

```python
from app.graph.schemas import SupervisorDecision
```

Purpose

Imports the Pydantic schema.

This ensures that the LLM always returns

```
next_agent

reasoning
```

in the correct format.

---

# Creating the LLM

```python
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)
```

Purpose

Creates the language model.

---

# Model

```python
model="llama-3.3-70b-versatile"
```

This tells Groq

```
Use Meta's Llama 3.3 70B model.
```

The model performs

- reasoning
- planning
- summarization
- routing
- coding
- analysis

---

# Temperature

```python
temperature=0
```

Temperature controls randomness.

---

Temperature = 0

```
Same input

↓

Nearly same output

↓

Deterministic
```

Good for

- routing
- classification
- decision making

---

Temperature = 1

```
Same input

↓

Different outputs

↓

Creative
```

Good for

- stories
- poems
- brainstorming

---

Why use 0?

Because we don't want random routing.

We want predictable decisions.

---

# Structured Output

```python
structured_llm = llm.with_structured_output(
    SupervisorDecision
)
```

This is one of the most powerful features of LangChain.

Instead of returning plain text,

the model returns

```
SupervisorDecision
```

automatically.

---

Without Structured Output

LLM returns

```
I think the researcher should continue.
```

Python must parse it manually.

---

With Structured Output

LLM returns

```python
SupervisorDecision(
    next_agent="researcher",
    reasoning="Need more information."
)
```

Ready to use.

---

# Prompt

```python
SUPERVISOR_PROMPT
```

This is called a **Prompt Template**.

It instructs the LLM.

Think of it as instructions given to a human employee.

---

Prompt Structure

```
Role

↓

Task

↓

Progress

↓

Available Agents

↓

Rules

↓

Decision
```

---

# Role

```
You are a supervisor...
```

Defines the AI's identity.

Without this,

the LLM has no context.

---

# Task

```
Task:

{task}
```

LangChain replaces

```
{task}
```

with

```python
state["task"]
```

Example

```
Research LangGraph
```

---

# Progress

```
Progress so far

{messages}
```

Provides memory.

Example

```
Supervisor routed

Research completed

Code written
```

The Supervisor now knows what has already happened.

---

# Available Agents

```
researcher

coder

critic
```

The LLM is only allowed to select one of these.

This aligns perfectly with our Pydantic schema.

---

# Rules

```
Do not call the same agent
more than twice.
```

This is Prompt Engineering.

Instead of writing Python logic,

we let the LLM follow natural language instructions.

---

# Preparing Messages

```python
messages_so_far = (
"\n".join(state["messages"])
if state["messages"]
else "None yet."
)
```

Purpose

Converts

```python
[
"A",

"B",

"C"
]
```

into

```
A

B

C
```

This makes the prompt much easier for the LLM to read.

---

# Creating the Prompt

```python
prompt = SUPERVISOR_PROMPT.format(...)
```

Python replaces

```
{task}

↓

Research LangGraph
```

and

```
{messages}

↓

Research completed...
```

Result

```
You are a supervisor...

Task:
Research LangGraph

Progress:

Research completed

Code written

Available agents...
```

This is the final prompt sent to Groq.

---

# Calling the LLM

```python
decision = structured_llm.invoke(prompt)
```

Execution

```
Prompt

↓

Groq

↓

LLM

↓

JSON

↓

Pydantic Validation

↓

SupervisorDecision
```

Now

```python
decision
```

is an object.

---

# Accessing the Response

Instead of

```python
decision["next_agent"]
```

we use

```python
decision.next_agent
```

Example

```python
decision.next_agent

↓

researcher
```

---

# Logging

```python
print(
f"[Supervisor] -> {decision.next_agent}"
)
```

Example

```
[Supervisor]

↓

researcher

↓

Need more information.
```

Very useful for debugging.

---

# Updating State

```python
return {
    ...
}
```

The Supervisor returns

```
next_agent

iteration_count

messages
```

LangGraph merges these into the shared state.

---

# Complete Execution

```
Current State

↓

Create Prompt

↓

Groq

↓

LLM Thinks

↓

Returns JSON

↓

Pydantic Validation

↓

SupervisorDecision

↓

Update State

↓

Route Next Agent
```

---

# Internal Architecture

```
          Shared State

                │

                ▼

      Build Prompt Template

                │

                ▼

          ChatGroq LLM

                │

                ▼

      Structured Output

                │

                ▼

     Pydantic Validation

                │

                ▼

      SupervisorDecision

                │

                ▼

      Update Shared State
```

---

# Why is this Better?

Old Version

```
if...

else...

hardcoded
```

New Version

```
AI

↓

Reason

↓

Plan

↓

Choose Agent
```

This makes the workflow adaptable.

If tomorrow you add

```
Planner

Searcher

Database Agent

Math Agent
```

the Supervisor can learn to route to them through the prompt and schema instead of rewriting complex Python logic.

---

# Interview Questions

### Why use an LLM as the Supervisor?

An LLM can understand the task, analyze progress, and dynamically choose the most appropriate agent instead of relying on hardcoded rules.

---

### What is `ChatGroq`?

`ChatGroq` is LangChain's wrapper for interacting with Groq-hosted language models.

---

### Why use `temperature=0`?

A temperature of 0 produces consistent and deterministic responses, making it ideal for routing and decision-making tasks.

---

### What does `with_structured_output()` do?

It forces the LLM to return output that conforms to a predefined Pydantic schema, ensuring predictable and validated responses.

---

### Why convert the messages list into a string?

Large language models consume text prompts. Joining the messages into a readable string gives the model the workflow history in a format it can understand.

---

### Why include available agents in the prompt?

Listing the available agents guides the model to choose only valid options and improves routing accuracy.

---

# Key Takeaways

- The Supervisor is now powered by an LLM instead of hardcoded logic.
- `ChatGroq` provides access to Groq-hosted language models.
- `temperature=0` makes routing deterministic.
- `with_structured_output()` guarantees valid, structured responses.
- The prompt provides the LLM with the task, progress, available agents, and routing rules.
- The LLM returns a `SupervisorDecision` object, which LangGraph uses to update the shared state and determine the next agent.