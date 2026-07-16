# Chapter 6: Execution Flow of the LangGraph Workflow

## Purpose

In the previous chapters, we created:

- Shared State (`state.py`)
- Supervisor Node (`supervisor.py`)
- Workflow Graph (`graph.py`)
- Entry Point (`main.py`)

Now let's understand **how everything works together** when we execute the project.

This chapter explains the **complete execution flow** of the application.

---

# High-Level Architecture

```
                    User

                      │

                      ▼

                  main.py

                      │

                      ▼

               build_graph()

                      │

                      ▼

              Compiled Graph

                      │

                      ▼

               Initial State

                      │

                      ▼

                Supervisor Node

                      │

             route_after_supervisor()

                      │

          ┌───────────┴───────────┐

          ▼                       ▼

     Researcher                 END

          │

          ▼

      Supervisor

          │

          ▼

        Loop Again
```

---

# Step 1 : User Starts the Program

Command

```bash
python app/main.py
```

Python begins executing

```
main.py
```

---

# Step 2 : Load Environment Variables

```python
load_dotenv()
```

Loads

```
.env
```

into memory.

Example

```
GROQ_API_KEY

DATABASE_URL

MODEL_NAME
```

Later every module can access these variables.

---

# Step 3 : Build the Graph

```python
app = build_graph()
```

Inside

```
graph.py
```

LangGraph creates

```
Nodes

+

Edges

+

Conditional Routing

+

Loop

↓

Compiled Workflow
```

Nothing executes yet.

Only the graph is constructed.

---

# Step 4 : Create Initial State

```python
{
    "task":"Research LangGraph",

    "messages":[],

    "next_agent":"supervisor",

    "iteration_count":0
}
```

This is the first shared state.

Think of it as

```
Shared Memory

Before Any Agent Executes
```

---

# Initial State Visualization

```
+-------------------------------------+

task

Research LangGraph

--------------------------------------

messages

[]

--------------------------------------

next_agent

supervisor

--------------------------------------

iteration_count

0

+-------------------------------------+
```

---

# Step 5 : invoke()

```python
app.invoke(state)
```

Purpose

Starts executing the workflow.

Flow

```
invoke()

↓

Read Entry Point

↓

Supervisor
```

---

# Step 6 : Supervisor Executes

Supervisor receives

```python
{
task,
messages,
next_agent,
iteration_count
}
```

Current State

```
Iteration

0
```

Console

```
[Supervisor]

iteration 0

task Research LangGraph
```

---

# Supervisor Decision

Condition

```python
iteration_count >= 2
```

Current

```
0
```

False

Supervisor returns

```python
{
"next_agent":"researcher",

"iteration_count":1,

"messages":[
"Supervisor routing to researcher (iteration 0)"
]
}
```

---

# Step 7 : LangGraph Merges State

Remember

Supervisor returned only

```python
{
"messages":...

"next_agent":...

"iteration_count":...
}
```

LangGraph automatically merges it.

Old State

```python
{
task:"Research",

messages:[],

next_agent:"supervisor",

iteration_count:0
}
```

↓

Merged

↓

```python
{
task:"Research",

messages:[
"Supervisor routing..."
],

next_agent:"researcher",

iteration_count:1
}
```

---

# Step 8 : Routing Function Executes

LangGraph now calls

```python
route_after_supervisor()
```

Current

```python
next_agent

=

researcher
```

Returns

```
researcher
```

Graph chooses

```
Researcher
```

---

# Decision Diagram

```
Supervisor

↓

next_agent ?

│

▼

researcher

↓

Researcher Node
```

---

# Step 9 : Researcher Executes

Researcher receives

Current State

```python
{
task,

messages,

next_agent,

iteration_count
}
```

Console

```
Researcher pretending to research...
```

Returns

```python
{
messages:[
"Researcher did stub work"
]
}
```

---

# State Merge

Before

```python
messages

↓

[
"Supervisor routing..."
]
```

Researcher returns

```python
[
"Researcher did stub work"
]
```

Because

```python
operator.add
```

LangGraph performs

```
Old Messages

+

New Messages
```

Result

```python
[
"Supervisor routing...",

"Researcher did stub work"
]
```

---

# Step 10 : Fixed Edge

Graph contains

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

No decision here.

Always goes back.

---

# Second Iteration

Supervisor receives

```python
iteration_count

=

1
```

Condition

```python
>=2
```

False

Supervisor again returns

```python
{
next_agent:"researcher",

iteration_count:2,

messages:[
"Supervisor routing..."
]
}
```

Workflow

```
Supervisor

↓

Researcher

↓

Supervisor
```

---

# Third Iteration

Supervisor now receives

```python
iteration_count

=

2
```

Condition

```
>=2
```

True

Returns

```python
{
next_agent:"END",

iteration_count:3
}
```

---

# Routing Function

Current

```
next_agent

=

END
```

Returns

```
END
```

LangGraph stops execution.

---

# Final State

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

This object is returned by

```python
app.invoke()
```

---

# Complete Timeline

```
Program Starts

↓

load_dotenv()

↓

build_graph()

↓

Compile Graph

↓

invoke()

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

↓

Print Output
```

---

# Complete State Transition

## Initial

```python
{
messages:[],

iteration_count:0
}
```

↓

Supervisor

↓

```python
{
messages:[
"Supervisor routing..."
],

iteration_count:1
}
```

↓

Researcher

↓

```python
{
messages:[

"Supervisor routing...",

"Researcher did stub work"

]
}
```

↓

Supervisor

↓

```python
{
iteration_count:2
}
```

↓

Researcher

↓

Messages Updated

↓

Supervisor

↓

END

---

# Internal Working of LangGraph

```
Current State

↓

Execute Current Node

↓

Node Returns Updates

↓

Merge Updates

↓

Routing Function

↓

Choose Next Node

↓

Execute Next Node

↓

Repeat Until END
```

---

# Why Shared State is Powerful

Without Shared State

```
Supervisor

(No idea what Researcher did)

↓

Researcher

(No idea what Supervisor decided)
```

Agents cannot collaborate.

---

With Shared State

```
Supervisor

↓

Shared State

↓

Researcher

↓

Shared State

↓

Writer

↓

Shared State

↓

Reviewer
```

Every agent works on the same information.

---

# invoke() Lifecycle

```
invoke()

↓

Create Execution Context

↓

Read State

↓

Execute Node

↓

Merge Updates

↓

Route

↓

Repeat

↓

END

↓

Return Final State
```

---

# Real Project Flow (Future)

Current

```
Supervisor

↓

Researcher

↓

END
```

Production Version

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

Critic

↓

Human Approval

↓

Supervisor

↓

END
```

The execution mechanism remains exactly the same.

Only the number of nodes increases.

---

# Interview Questions

### Explain the execution flow of a LangGraph application.

A LangGraph application starts by creating a shared state and compiling the graph. The graph executes from the entry node, each node returns updates to the shared state, LangGraph merges those updates, determines the next node using routing logic, and continues until the `END` node is reached.

---

### What happens after a node returns a dictionary?

LangGraph merges the returned dictionary into the existing shared state using the reducers defined in the state schema.

---

### Does every node receive the same state?

Yes. Every node receives the latest version of the shared state, including all updates made by previous nodes.

---

### Who decides the next node?

The routing function (such as `route_after_supervisor`) decides the next node based on the current shared state.

---

### What stops the workflow?

When the routing function returns `END`, LangGraph terminates the workflow and returns the final state.

---

# Key Takeaways

- `main.py` starts the execution by invoking the compiled graph.
- The graph begins at the entry point (`Supervisor`).
- Each node receives the current shared state.
- Nodes return only the fields they want to update.
- LangGraph automatically merges updates into the shared state.
- The routing function determines the next node dynamically.
- Fixed edges create loops between nodes.
- The workflow continues until `END` is returned.
- The final state contains all accumulated updates and is returned by `invoke()`.