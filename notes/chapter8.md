# Chapter 8: Structured Output with Pydantic (`schemas.py`)

## File Location

```
backend/app/graph/schemas.py
```

---

# Purpose

Until now, our Supervisor was **hardcoded**.

Example:

```python
return {
    "next_agent": "researcher"
}
```

This means the Supervisor always selected the same agent.

In a real AI system, the **LLM should decide** which agent should work next.

However, there is a problem.

Large Language Models generate **natural language**, not Python objects.

Example output

```
I think the researcher should continue because more information is required.
```

This cannot directly control our graph.

We need a way to force the LLM to return structured data.

That is where **Pydantic** comes in.

---

# What is Pydantic?

Pydantic is a Python library used for

- Data validation
- Data parsing
- Type checking
- Structured objects

Think of it as a validator between the LLM and your application.

Instead of accepting random text,

it forces the LLM to produce a predefined structure.

---

# Why do we need Structured Output?

Imagine asking the LLM

```
Which agent should execute next?
```

Possible responses

Example 1

```
Researcher
```

Example 2

```
I think the researcher should continue.
```

Example 3

```
Let's ask the coding expert first.
```

Example 4

```
The task is complete.
```

Every response is different.

Our Python program cannot reliably understand all of them.

---

# The Solution

Instead of asking for free-form text,

we ask the LLM to generate

```
{
    "next_agent":"researcher",
    "reasoning":"Need more information."
}
```

Now our application can safely process the response.

---

# Installing Pydantic

```bash
pip install pydantic
```

Update dependencies

```bash
pip freeze > requirements.txt
```

---

# Code

```python
from pydantic import BaseModel, Field
from typing import Literal

class SupervisorDecision(BaseModel):

    next_agent: Literal[
        "researcher",
        "coder",
        "critic",
        "END"
    ] = Field(
        description="Which agent should act next, or END if the task is complete"
    )

    reasoning: str = Field(
        description="One sentence explaining why this agent was chosen"
    )
```

---

# Import BaseModel

```python
from pydantic import BaseModel
```

Purpose

Every Pydantic model inherits from

```
BaseModel
```

Think of it like

```
class Student(BaseModel)
```

or

```
class User(BaseModel)
```

It automatically provides

- Validation
- Parsing
- Serialization
- Error checking

---

# Import Field

```python
from pydantic import Field
```

Purpose

Adds metadata to fields.

Example

```python
Field(
description="..."
)
```

This description is also sent to the LLM.

It helps the LLM understand what is expected.

---

# Import Literal

```python
from typing import Literal
```

Purpose

Restricts values.

Example

```python
Literal[
"researcher",
"coder"
]
```

The value **must** be one of these.

---

# Why Literal?

Without Literal

```python
next_agent: str
```

The LLM might return

```
developer

search

google

assistant

random text
```

Your graph would fail.

---

With Literal

```python
Literal[
"researcher",
"coder",
"critic",
"END"
]
```

Only these values are valid.

```
researcher ✅

coder ✅

critic ✅

END ✅

writer ❌

google ❌

hello ❌
```

---

# Creating the Model

```python
class SupervisorDecision(BaseModel):
```

This defines the structure of the LLM response.

Think of it as a contract.

The LLM must follow this structure.

---

# next_agent

```python
next_agent: Literal[
"researcher",
"coder",
"critic",
"END"
]
```

Purpose

Stores which agent should execute next.

Possible values

```
researcher

coder

critic

END
```

Nothing else is allowed.

---

# reasoning

```python
reasoning: str
```

Purpose

Stores a short explanation.

Example

```
Need more information.

Code requires implementation.

Review the generated output.

Task is complete.
```

This explanation is useful for

- Debugging
- Logs
- UI
- Human approval

---

# Example Valid Output

```json
{
  "next_agent":"researcher",
  "reasoning":"More factual information is required."
}
```

---

# Example Invalid Output

```json
{
    "next_agent":"writer"
}
```

Validation Error

because

```
writer
```

is not inside

```
Literal[
researcher,
coder,
critic,
END
]
```

---

# How Validation Works

```
LLM

↓

JSON

↓

Pydantic

↓

Valid ?

│

├── Yes

│      ↓

│   Python Object

│

└── No

       ↓

   Validation Error
```

---

# Why is this important?

Without validation

```
LLM

↓

Random Text

↓

Application Crash
```

With validation

```
LLM

↓

Structured JSON

↓

Validated

↓

Safe Python Object
```

---

# Internal Working

```
Prompt

↓

LLM

↓

JSON

↓

Pydantic Validation

↓

SupervisorDecision Object

↓

Graph Routing
```

---

# Real Example

Suppose the LLM returns

```json
{
  "next_agent":"critic",
  "reasoning":"The generated code should be reviewed."
}
```

Pydantic converts it into

```python
SupervisorDecision(
    next_agent="critic",
    reasoning="The generated code should be reviewed."
)
```

Now you can access

```python
decision.next_agent
```

instead of parsing JSON manually.

---

# Benefits of Structured Output

- Prevents invalid agent names
- Eliminates manual JSON parsing
- Provides type safety
- Eases debugging
- Makes AI responses predictable
- Integrates seamlessly with LangChain

---

# Interview Questions

### What is Pydantic?

Pydantic is a Python library for data validation and structured models using Python type hints.

---

### Why do we use BaseModel?

`BaseModel` defines a schema that validates incoming data and converts it into Python objects.

---

### What is Literal?

`Literal` restricts a value to a predefined set of allowed options.

---

### Why not use `str` for `next_agent`?

Using `str` allows any value. `Literal` ensures that only valid agent names can be returned by the LLM.

---

### What is the purpose of `Field`?

`Field` adds metadata such as descriptions, defaults, and validation rules. The descriptions also help the LLM understand the expected output.

---

### Why is structured output better than plain text?

Structured output is predictable, machine-readable, and validated. Plain text can vary in format and is difficult to parse reliably.

---

# Key Takeaways

- Pydantic provides data validation and structured models.
- `BaseModel` defines the schema of the LLM response.
- `Literal` restricts the allowed values for `next_agent`.
- `Field` provides descriptions and metadata.
- Structured output ensures that the LLM returns predictable, valid data.
- This schema becomes the contract between the Supervisor LLM and the LangGraph workflow.