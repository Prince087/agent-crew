# Chapter 5: Main Entry Point (`main.py`)

**File Location**

```
backend/app/main.py
```

---

# Purpose

The `main.py` file is the **entry point** of the application.

It is responsible for:

- Loading environment variables.
- Building the LangGraph workflow.
- Providing the initial state.
- Executing the graph.
- Printing the final output.

Think of it as the **starting point** of the entire application.

When we run

```bash
python app/main.py
```

Python starts executing from this file.

---

# Complete Code

```python
from dotenv import load_dotenv
load_dotenv()

from app.graph.graph import build_graph

def main():
    app = build_graph()

    result = app.invoke({
        "task": "Research LangGraph multi-agent patterns",
        "messages": [],
        "next_agent": "supervisor",
        "iteration_count": 0,
    })

    print("\nFinal state:")
    print(result)

if __name__ == "__main__":
    main()
```

---

# Project Execution Flow

```
User Runs

python app/main.py

        │

        ▼

Load Environment Variables

        │

        ▼

Build LangGraph

        │

        ▼

Create Initial State

        │

        ▼

Execute Graph

        │

        ▼

Receive Final State

        │

        ▼

Print Output
```

---

# Import dotenv

```python
from dotenv import load_dotenv
```

## Purpose

Imports the `load_dotenv()` function.

This function loads environment variables from the `.env` file into Python.

Example

```
.env

↓

GROQ_API_KEY=xxxxxxxx
```

After loading

```python
os.getenv("GROQ_API_KEY")
```

returns the API key.

---

# Loading Environment Variables

```python
load_dotenv()
```

Purpose

Reads the `.env` file automatically.

Without this

```python
os.getenv("GROQ_API_KEY")
```

returns

```
None
```

because Python never loaded the file.

---

# Why do we need environment variables?

Never write API keys directly.

❌ Wrong

```python
API_KEY = "sk-abcdef123"
```

✅ Correct

```
.env

↓

GROQ_API_KEY=sk-abcdef123
```

Then

```python
os.getenv("GROQ_API_KEY")
```

Advantages

- Better security
- Easier deployment
- Prevents accidentally uploading secrets to GitHub

---

# Importing the Graph

```python
from app.graph.graph import build_graph
```

Purpose

Imports the workflow created in

```
graph.py
```

Remember

```
graph.py

↓

Creates Graph

↓

Compiles Graph

↓

Returns Runnable Graph
```

---

# main()

```python
def main():
```

Purpose

Contains the complete execution logic of the application.

This function performs

1. Build Graph
2. Execute Graph
3. Print Result

---

# Building the Graph

```python
app = build_graph()
```

Purpose

Creates the compiled LangGraph application.

Flow

```
build_graph()

↓

Create Nodes

↓

Create Edges

↓

Compile

↓

Runnable Graph
```

Now

```
app
```

contains the executable workflow.

---

# invoke()

```python
result = app.invoke(...)
```

This is one of the most important functions in LangGraph.

Purpose

Starts the workflow execution.

Think of it like

```
Run Graph
```

Flow

```
Initial State

↓

Supervisor

↓

Researcher

↓

Supervisor

↓

END

↓

Final State
```

---

# Initial State

```python
{
    "task":
    "Research LangGraph multi-agent patterns",

    "messages":[],

    "next_agent":"supervisor",

    "iteration_count":0
}
```

This dictionary becomes the initial shared state.

---

## task

```python
"task":
"Research LangGraph multi-agent patterns"
```

Purpose

The user request.

Every node can access it.

Supervisor

```python
state["task"]
```

Researcher

```python
state["task"]
```

Future Writer

```python
state["task"]
```

---

## messages

```python
"messages":[]
```

Initially empty.

As agents execute,

messages grow.

Example

```
[]

↓

Supervisor

↓

[
"Supervisor routed"
]

↓

Researcher

↓

[
"Supervisor routed",
"Research completed"
]
```

---

## next_agent

```python
"next_agent":
"supervisor"
```

Purpose

Determines which node executes first.

The graph starts with

```
Supervisor
```

Later the Supervisor changes this value.

---

## iteration_count

```python
0
```

Purpose

Keeps track of workflow iterations.

Example

```
Iteration 0

↓

Iteration 1

↓

Iteration 2

↓

END
```

---

# Graph Execution

When

```python
app.invoke(...)
```

is called

LangGraph performs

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

Supervisor

↓

END

↓

Return Final State
```

Everything happens automatically.

---

# Final State

```python
print("\nFinal state:")
```

Purpose

Displays

```
Final state:
```

before printing the result.

---

# Printing the Result

```python
print(result)
```

Suppose

Final State

```python
{
    "task":"Research LangGraph",

    "messages":[
        "Supervisor routing to researcher (iteration 0)",
        "Researcher did stub work",
        "Supervisor routing to researcher (iteration 1)",
        "Researcher did stub work"
    ],

    "next_agent":"END",

    "iteration_count":3
}
```

This is exactly what gets printed.

---

# if __name__ == "__main__"

```python
if __name__ == "__main__":
```

One of the most common Python interview questions.

---

# What is __name__?

Every Python file has a built-in variable called

```
__name__
```

When the file is executed directly

```
__name__

=

"__main__"
```

When imported

```
__name__

=

File Name
```

---

# Example

File

```
main.py
```

Run

```bash
python main.py
```

Then

```python
print(__name__)
```

Output

```
__main__
```

---

If another file imports it

```python
import main
```

Then

```python
print(main.__name__)
```

Output

```
main
```

---

# Why use it?

Suppose

```python
def main():
    ...
```

Without

```python
if __name__=="__main__":
```

the code executes immediately whenever another file imports it.

That is usually undesirable.

With this check

```
Imported

↓

Functions Available

↓

No Execution
```

Only when the file is run directly does

```
main()
```

execute.

---

# Complete Execution Diagram

```
python app/main.py

        │

        ▼

load_dotenv()

        │

        ▼

build_graph()

        │

        ▼

Compiled Graph

        │

        ▼

invoke()

        │

        ▼

Supervisor

        │

        ▼

Researcher

        │

        ▼

Supervisor

        │

        ▼

END

        │

        ▼

Return Final State

        │

        ▼

Print Result
```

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

↓

Supervisor

↓

Researcher

↓

Supervisor

↓

END

---

### Final

```python
{
    "task":"Research LangGraph",

    "messages":[
        "Supervisor routing to researcher (iteration 0)",
        "Researcher did stub work",
        "Supervisor routing to researcher (iteration 1)",
        "Researcher did stub work"
    ],

    "next_agent":"END",

    "iteration_count":3
}
```

---

# invoke() vs stream()

Current

```python
app.invoke(state)
```

Behavior

```
Run Entire Graph

↓

Return Final Result
```

---

Later

```python
app.stream(state)
```

Behavior

```
Supervisor Finished

↓

Send Update

↓

Researcher Finished

↓

Send Update

↓

Writer Finished

↓

Send Update

↓

Reviewer Finished

↓

Send Update
```

Streaming is useful for building real-time chat interfaces.

---

# Interview Questions

### What is the purpose of `main.py`?

It is the application's entry point. It loads environment variables, builds the graph, executes the workflow, and prints the final result.

---

### Why do we use `load_dotenv()`?

It loads environment variables from the `.env` file so sensitive information like API keys is not hardcoded.

---

### What does `build_graph()` return?

It returns a **compiled LangGraph workflow**, which is an executable graph.

---

### What does `invoke()` do?

`invoke()` starts the workflow with an initial state and returns the final state after all nodes have finished executing.

---

### Why do we initialize `messages` with an empty list?

At the beginning of execution, no agent has produced any output, so the message history is empty.

---

### Why do we initialize `next_agent` as `"supervisor"`?

The Supervisor is the first node responsible for deciding how the workflow should proceed.

---

### What is the purpose of `if __name__ == "__main__"`?

It ensures that `main()` is executed only when the file is run directly, not when it is imported by another module.

---

### What is the difference between `invoke()` and `stream()`?

- `invoke()` waits for the entire workflow to finish before returning the result.
- `stream()` returns intermediate updates as each node completes, enabling real-time interfaces.

---

# Key Takeaways

- `main.py` is the starting point of the application.
- `load_dotenv()` loads environment variables from `.env`.
- `build_graph()` creates the executable LangGraph workflow.
- `invoke()` runs the graph from the initial state to completion.
- The initial state contains `task`, `messages`, `next_agent`, and `iteration_count`.
- The final state contains all updates made by the agents.
- `if __name__ == "__main__"` is a standard Python pattern to control script execution.
- Later, `invoke()` can be replaced with `stream()` to support live updates in a frontend application.