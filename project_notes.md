# Agent Crew Project Notes

# Chapter 1: Initial Project Setup

## Project Overview

**Project Name:** Agent Crew

**Goal:**
Build a Multi-Agent AI System using LangGraph where multiple AI agents collaborate to solve a user task. Each agent performs a specific responsibility (planning, researching, writing, reviewing), and LangGraph manages the workflow between them.

---

# Tech Stack

| Technology | Purpose |
|------------|---------|
| Node.js | JavaScript runtime environment |
| TypeScript | Adds static typing and better developer experience |
| npm | Package manager for installing dependencies |
| LangGraph | Creates workflows between AI agents |
| LangChain | Framework for building LLM applications |
| Groq API | Provides fast LLM inference |
| dotenv | Loads environment variables securely |
| Zod | Validates AI responses and data structures |
| Git | Version control |
| GitHub | Remote repository hosting |

---

# Step 1: Create Project

```bash
mkdir agent-crew
cd agent-crew
```

### Explanation

- `mkdir` creates a new project folder.
- `cd` moves inside the project directory.

Project structure after this step:

```

agent-crew/

```

---

# Step 2: Initialize npm

```bash
npm init -y
```

### Purpose

Initializes a Node.js project.

Creates:

```

package.json

```

### Why do we need package.json?

It stores

- Project information
- Installed dependencies
- Scripts
- Version information

Example

```json
{
  "name": "agent-crew",
  "version": "1.0.0"
}
```

---

# Step 3: Install Main Dependencies

```bash
npm install @langchain/langgraph @langchain/core @langchain/groq zod dotenv
```

## 1. @langchain/langgraph

Purpose:

Creates workflows between multiple AI agents.

Without LangGraph

```

LLM → Response

```

With LangGraph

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

Response

```

Main Features

- Nodes
- Edges
- Shared State
- Conditional Routing
- Loops

---

## 2. @langchain/core

Purpose:

Provides the core building blocks of LangChain.

Includes

- Prompt Templates
- Messages
- Runnable Interfaces
- Base Classes

Think of it as the foundation of LangChain.

---

## 3. @langchain/groq

Purpose

Connects LangChain with Groq's LLM API.

Example

```

Application

↓

ChatGroq

↓

Groq API

↓

Llama Model

↓

Response

```

---

## 4. dotenv

Purpose

Stores secret values securely.

Instead of

```ts
const apiKey = "abc123";
```

Create a `.env` file

```
GROQ_API_KEY=your_key_here
```

Load it in code

```ts
import "dotenv/config";
```

Access it

```ts
process.env.GROQ_API_KEY
```

Advantages

- Keeps API keys secure
- Prevents committing secrets to GitHub
- Easy to change environment variables

---

## 5. Zod

Purpose

Validates data structures.

Example

```ts
const UserSchema = z.object({
    name: z.string(),
    age: z.number()
});
```

If the AI returns

```json
{
"name":"Prince",
"age":"twenty"
}
```

Zod throws an error because age should be a number.

---

# Step 4: Install Development Dependencies

```bash
npm install -D typescript tsx @types/node
```

### What is a Development Dependency?

Packages needed only during development, not in production.

Stored inside

```
devDependencies
```

---

## TypeScript

Purpose

Adds

- Static typing
- Error checking
- Better IntelliSense
- Easier maintenance

Example

```ts
let age: number = 20;
```

Wrong

```ts
age = "Twenty";
```

TypeScript immediately reports an error.

---

## TSX

Purpose

Runs TypeScript files directly.

Without tsx

```

TypeScript

↓

Compile

↓

JavaScript

↓

Run

```

With tsx

```

TypeScript

↓

Run Directly

```

Command

```bash
npx tsx src/index.ts
```

---

## @types/node

Purpose

Provides TypeScript definitions for Node.js.

Allows TypeScript to understand

- process
- fs
- path
- Buffer
- http

Without this package, TypeScript shows errors for built-in Node APIs.

---

# Step 5: Initialize TypeScript

```bash
npx tsc --init
```

Creates

```
tsconfig.json
```

Purpose

Controls how TypeScript compiles the project.

Common Settings

```json
{
    "rootDir":"./src",
    "outDir":"./dist",
    "module":"NodeNext",
    "moduleResolution":"NodeNext",
    "target":"ES2022"
}
```

---

# Step 6: Project Structure

```

agent-crew/

│

├── src/

│ ├── agents/

│ ├── graph/

│ ├── tools/

│ └── index.ts

│

├── node_modules/

├── package.json

├── package-lock.json

├── tsconfig.json

├── .gitignore

└── .env

```

---

# Important Files

| File | Purpose |
|------|---------|
| package.json | Project metadata and dependencies |
| package-lock.json | Locks dependency versions |
| tsconfig.json | TypeScript configuration |
| .env | Stores environment variables |
| .gitignore | Prevents unnecessary files from being pushed to GitHub |

---

# Git Ignore

```
node_modules/
dist/
.env
```

Reason

- node_modules is huge and can be reinstalled.
- dist contains compiled files.
- .env contains secret API keys.

---

# Summary

- Created a Node.js project.
- Installed LangGraph and LangChain.
- Configured TypeScript.
- Added secure environment variable support.
- Prepared the project for building a multi-agent AI workflow.

---

# Chapter 2: Shared State (state.ts)

File Location

```
src/graph/state.ts
```

---

# Purpose

The shared state is the **central memory** of the LangGraph workflow.

Every agent can

- Read data
- Update data
- Pass information to the next agent

Instead of manually passing variables between agents, LangGraph automatically shares this state.

---

# Workflow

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

Final Response

```

Every node receives the same state object.

---

# Code

```ts
import { Annotation } from "@langchain/langgraph";

export const AgentState = Annotation.Root({
  task: Annotation<string>(),

  messages: Annotation<string[]>({
    reducer: (curr, update) => curr.concat(update),
    default: () => [],
  }),

  nextAgent: Annotation<string>({
    reducer: (_, update) => update,
    default: () => "supervisor",
  }),

  iterationCount: Annotation<number>({
    reducer: (_, update) => update,
    default: () => 0,
  }),
});

export type AgentStateType = typeof AgentState.State;
```

---

# Annotation

Purpose

Defines a typed state variable that LangGraph can manage.

Syntax

```ts
Annotation<Type>()
```

Example

```ts
task: Annotation<string>()
```

This tells LangGraph that task is a string.

---

# Annotation.Root()

Purpose

Creates the complete shared state.

Structure

```

AgentState

│

├── task

├── messages

├── nextAgent

└── iterationCount

```

Every node receives this object.

---

# State Variables

## 1. task

```ts
task: Annotation<string>()
```

Purpose

Stores the user's request.

Example

```text
"Write a blog on Artificial Intelligence."
```

Accessible by every node.

---

## 2. messages

```ts
messages: Annotation<string[]>({
    reducer:(curr,update)=>curr.concat(update),
    default:()=>[]
})
```

Purpose

Stores all messages generated by different agents.

Initial Value

```ts
[]
```

Example

After Researcher

```ts
[
"AI was introduced in 1956"
]
```

After Writer

```ts
[
"AI was introduced in 1956",
"Blog draft completed"
]
```

---

# Reducer

Definition

A reducer defines **how new data is merged with existing state**.

Current Messages

```ts
[
"Research Complete"
]
```

Writer returns

```ts
[
"Draft Complete"
]
```

Reducer

```ts
curr.concat(update)
```

Result

```ts
[
"Research Complete",
"Draft Complete"
]
```

Nothing is lost.

---

# Default

```ts
default:()=>[]
```

When the graph starts,

messages = []

---

## 3. nextAgent

```ts
nextAgent: Annotation<string>({
    reducer:(_,update)=>update,
    default:()=>"supervisor"
})
```

Purpose

Determines which node executes next.

Initial Value

```
supervisor
```

Possible Values

```
supervisor

researcher

writer

reviewer

END
```

Reducer

```ts
(_,update)=>update
```

Always replaces the old value.

---

## 4. iterationCount

```ts
iterationCount: Annotation<number>({
    reducer:(_,update)=>update,
    default:()=>0
})
```

Purpose

Tracks how many workflow iterations have been completed.

Used to prevent infinite loops.

Example

```
Iteration 1

↓

Iteration 2

↓

Iteration 3

↓

Stop after maximum limit
```

---

# AgentStateType

```ts
export type AgentStateType = typeof AgentState.State;
```

Purpose

Automatically generates the TypeScript type for the state.

Equivalent to

```ts
type AgentStateType={
task:string;
messages:string[];
nextAgent:string;
iterationCount:number;
}
```

Automatically stays updated whenever the state changes.

---

# State Evolution

Initial State

```ts
{
task:"Write a blog on AI",
messages:[],
nextAgent:"supervisor",
iterationCount:0
}
```

After Supervisor

```ts
{
task:"Write a blog on AI",
messages:[],
nextAgent:"researcher",
iterationCount:0
}
```

After Researcher

```ts
{
task:"Write a blog on AI",
messages:[
"AI was introduced in 1956"
],
nextAgent:"writer",
iterationCount:0
}
```

After Writer

```ts
{
task:"Write a blog on AI",
messages:[
"AI was introduced in 1956",
"Blog draft completed"
],
nextAgent:"reviewer",
iterationCount:1
}
```

---

# Interview Questions

### What is shared state?

A shared object that stores information accessible to every node in the workflow.

---

### Why do we need shared state?

To allow multiple AI agents to communicate and exchange information without manually passing variables.

---

### What is a reducer?

A function that defines how new state updates are merged with the existing state.

---

### Why is messages using concat()?

To preserve previous messages instead of replacing them.

---

### Why is iterationCount needed?

To prevent infinite loops in workflows.

---

# Key Takeaways

- Shared state is the backbone of the LangGraph workflow.
- Every node reads from and writes to the same state.
- `Annotation` defines typed state variables.
- Reducers control how updates are merged.
- `messages` accumulates history using `concat()`.
- `nextAgent` controls workflow routing.
- `iterationCount` prevents infinite execution.
- `AgentStateType` provides automatic TypeScript type safety.








# Chapter 3: Supervisor Node (Hardcoded Routing)

**File Location**

```
src/graph/supervisor.ts
```

---

# Purpose

The **Supervisor Node** acts as the **controller (brain)** of the entire workflow.

Its responsibility is to decide **which agent should execute next**.

At this stage, we are **not using an LLM** (like Groq or GPT) to make decisions. Instead, the routing logic is **hardcoded** to verify that the LangGraph workflow executes correctly.

This is a common development practice because it allows us to test the graph structure before integrating AI.

---

# Why Hardcode the Logic?

Before adding an LLM, we first want to verify that:

- The graph executes successfully.
- State updates correctly.
- Nodes communicate through the shared state.
- The graph loops correctly.
- The graph stops when expected.

Hardcoded routing makes debugging much easier because the output is predictable.

---

# Code

```ts
import { AgentStateType } from "./state.js";

export async function supervisorNode(state: AgentStateType) {
  console.log(`[Supervisor] iteration ${state.iterationCount}, task: ${state.task}`);

  if (state.iterationCount >= 2) {
    return {
      nextAgent: "END",
      iterationCount: state.iterationCount + 1
    };
  }

  return {
    nextAgent: "researcher",
    iterationCount: state.iterationCount + 1,
    messages: [
      `Supervisor routing to researcher (iteration ${state.iterationCount})`
    ],
  };
}
```

---

# Import

```ts
import { AgentStateType } from "./state.js";
```

### Purpose

Imports the shared state type created in `state.ts`.

This provides type safety.

Without it

```ts
state.task
```

could contain any value.

With TypeScript

```ts
state.task
```

is guaranteed to be a string.

---

# Supervisor Function

```ts
export async function supervisorNode(state: AgentStateType)
```

### Purpose

Defines a LangGraph node.

Every node in LangGraph receives the current shared state as input.

Input

```
Current Shared State
```

Output

```
Updated State
```

---

# Why is it async?

```ts
async function
```

Currently, there are no asynchronous operations.

However, in future versions the supervisor will call an LLM.

Example

```
Supervisor

↓

Groq API

↓

Decision

↓

Next Agent
```

Since API calls are asynchronous, defining the function as `async` now avoids changing the function signature later.

---

# Console Log

```ts
console.log(
 `[Supervisor] iteration ${state.iterationCount}, task: ${state.task}`
);
```

### Purpose

Prints the current workflow status.

Example Output

```
[Supervisor] iteration 0, task: Build an AI Resume
```

Useful for debugging.

It confirms

- Current iteration
- Current task
- Supervisor execution

---

# Stopping Condition

```ts
if(state.iterationCount >= 2)
```

### Purpose

Stops the workflow after two iterations.

Without this condition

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

Infinite Loop
```

With the stopping condition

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

# Returning END

```ts
return{
    nextAgent:"END",
    iterationCount:state.iterationCount+1
}
```

### Purpose

Signals LangGraph that execution should terminate.

State becomes

```ts
{
nextAgent:"END",
iterationCount:3
}
```

The graph finishes execution.

---

# Normal Routing

If the stopping condition is false

```ts
return{
    nextAgent:"researcher",
    iterationCount:state.iterationCount+1,
    messages:[
      `Supervisor routing to researcher (iteration ${state.iterationCount})`
    ]
}
```

### Purpose

Updates three parts of the shared state.

---

## nextAgent

```ts
nextAgent:"researcher"
```

Tells LangGraph which node should execute next.

Workflow

```
Supervisor

↓

Researcher
```

---

## iterationCount

```ts
iterationCount:
state.iterationCount+1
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

---

## messages

```ts
messages:[
`Supervisor routing to researcher (iteration ${state.iterationCount})`
]
```

Purpose

Adds a message to the shared history.

Because `messages` uses

```ts
curr.concat(update)
```

inside `state.ts`

the new message is appended instead of replacing previous messages.

Example

Before

```ts
[
"Research Complete"
]
```

After

```ts
[
"Research Complete",
"Supervisor routing to researcher"
]
```

---

# Execution Flow

Initial State

```ts
{
task:"Write a blog",
messages:[],
nextAgent:"supervisor",
iterationCount:0
}
```

↓

Supervisor Executes

↓

Logs

```
Iteration 0
```

↓

Returns

```ts
{
nextAgent:"researcher",
iterationCount:1,
messages:[
"Supervisor routing to researcher (iteration 0)"
]
}
```

↓

Researcher Executes

↓

Returns to Supervisor

↓

Supervisor Executes Again

↓

Iteration = 2

↓

Returns

```ts
{
nextAgent:"END",
iterationCount:3
}
```

↓

Workflow Stops

---

# State Changes

### Initial State

```ts
{
task:"Build AI Resume",
messages:[],
nextAgent:"supervisor",
iterationCount:0
}
```

---

### After First Supervisor Execution

```ts
{
task:"Build AI Resume",
messages:[
"Supervisor routing to researcher (iteration 0)"
],
nextAgent:"researcher",
iterationCount:1
}
```

---

### After Second Supervisor Execution

```ts
{
task:"Build AI Resume",
messages:[
"Supervisor routing to researcher (iteration 0)",
"Supervisor routing to researcher (iteration 1)"
],
nextAgent:"researcher",
iterationCount:2
}
```

---

### Final Execution

```ts
{
task:"Build AI Resume",
messages:[
"Supervisor routing to researcher (iteration 0)",
"Supervisor routing to researcher (iteration 1)"
],
nextAgent:"END",
iterationCount:3
}
```

---

# Why Do We Increment `iterationCount` Before Returning?

Instead of

```ts
iterationCount:state.iterationCount
```

we write

```ts
iterationCount:
state.iterationCount+1
```

This ensures the workflow progresses and eventually reaches the stopping condition.

Without incrementing, the graph would never stop.

---

# Interview Questions

### What is the Supervisor Node?

The Supervisor Node is the controller of the workflow. It decides which agent should execute next based on the current shared state.

---

### Why is the routing hardcoded?

Hardcoded routing is used during development to verify that the LangGraph workflow, state updates, and looping behavior work correctly before integrating an LLM.

---

### Why is the function async?

Although no asynchronous work is done currently, the Supervisor will later call an LLM (e.g., Groq), which requires asynchronous API requests.

---

### What does `nextAgent` do?

It tells LangGraph which node should execute next.

Examples:

- `"researcher"` → Execute the Researcher Node.
- `"writer"` → Execute the Writer Node.
- `"END"` → Stop the workflow.

---

### Why do we log the state?

Logging helps debug the workflow by showing which node is running, the current iteration, and the task being processed.

---

# Key Takeaways

- The Supervisor Node acts as the decision-maker of the workflow.
- It receives the shared state and returns updates to that state.
- Hardcoded routing is useful for testing the graph before using an LLM.
- `nextAgent` determines the next node to execute.
- `iterationCount` prevents infinite loops.
- Returning `"END"` terminates the LangGraph execution.
- Messages are appended to the shared history using the reducer defined in `state.ts`.





# Chapter 4: Building the Workflow Graph (graph.ts)

**File Location**

```
src/graph/graph.ts
```

---

# Purpose

The `graph.ts` file defines the **workflow** of the entire multi-agent system.

It answers three important questions:

1. Which nodes (agents) exist?
2. How are these nodes connected?
3. When should the workflow stop?

LangGraph uses this file to execute the workflow in the correct order.

Think of it as the **roadmap** or **flowchart** of your AI agents.

---

# Workflow Diagram

```
            START
               │
               ▼
        Supervisor
          │
          │
   nextAgent = researcher
          │
          ▼
      Researcher
          │
          │
          ▼
      Supervisor
          │
          │
 iteration >= 2 ?
      │          │
     NO         YES
      │          │
      ▼          ▼
 Researcher      END
```

The workflow continues until the supervisor decides to stop.

---

# Complete Code

```ts
import { StateGraph, END } from "@langchain/langgraph";
import { AgentState, AgentStateType } from "./state.js";
import { supervisorNode } from "./supervisor.js";

async function researcherStub(state: AgentStateType) {
  console.log("[Researcher] pretending to research...");
  return {
    messages: ["Researcher did stub work"],
  };
}

function routeAfterSupervisor(state: AgentStateType): string {
  return state.nextAgent === "END" ? END : "researcher";
}

export function buildGraph() {
  const graph = new StateGraph(AgentState)
    .addNode("supervisor", supervisorNode)
    .addNode("researcher", researcherStub)
    .addEdge("__start__", "supervisor")
    .addConditionalEdges("supervisor", routeAfterSupervisor, {
      researcher: "researcher",
      [END]: END,
    })
    .addEdge("researcher", "supervisor");

  return graph.compile();
}
```

---

# Imports

```ts
import { StateGraph, END } from "@langchain/langgraph";
```

## StateGraph

Purpose

Creates a workflow graph where nodes are connected using edges.

Think of it as an empty flowchart.

Initially

```
Graph

(No Nodes)

(No Edges)
```

Later we add

- Nodes
- Connections
- Routing
- Ending conditions

---

## END

Purpose

Special constant provided by LangGraph.

It tells LangGraph

> Stop execution.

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

Forever...
```

we get

```
Supervisor

↓

END

Workflow Finished
```

---

# Importing Shared State

```ts
import { AgentState, AgentStateType } from "./state.js";
```

Purpose

Imports

- Shared state definition
- Shared state type

Every node in the graph uses this state.

---

# Importing Supervisor

```ts
import { supervisorNode } from "./supervisor.js";
```

Purpose

Imports the Supervisor Node created earlier.

Later we register it inside the graph.

---

# Researcher Stub

```ts
async function researcherStub(state: AgentStateType)
```

## Purpose

Currently, the researcher is **only a placeholder (stub)**.

A stub is a temporary implementation used while building the project.

Instead of calling an LLM

```
Researcher

↓

Groq API

↓

Internet Search

↓

Summary
```

we simply print

```
Pretending to research...
```

---

# Console Log

```ts
console.log("[Researcher] pretending to research...");
```

Purpose

Helps verify that the graph actually reaches the researcher node.

Output

```
[Researcher] pretending to research...
```

---

# Returning Messages

```ts
return{
messages:[
"Researcher did stub work"
]
}
```

This updates

```
state.messages
```

Because messages use

```ts
curr.concat(update)
```

the new message gets appended.

Example

Before

```ts
[
"Supervisor routing..."
]
```

After

```ts
[
"Supervisor routing...",
"Researcher did stub work"
]
```

---

# routeAfterSupervisor()

```ts
function routeAfterSupervisor(state: AgentStateType): string
```

Purpose

Determines where the graph should go after executing the Supervisor.

This is called a **routing function**.

---

# Logic

```ts
return state.nextAgent==="END"
? END
: "researcher";
```

Meaning

If

```
nextAgent = END
```

Stop the graph.

Otherwise

```
Go to Researcher
```

---

Flow

```
Supervisor

↓

nextAgent ?

↓

END ?

│        │

YES      NO

│        │

▼        ▼

END   Researcher
```

---

# buildGraph()

```ts
export function buildGraph()
```

Purpose

Creates and configures the complete workflow.

This function is responsible for

- Creating the graph
- Registering nodes
- Connecting nodes
- Defining routing rules
- Compiling the workflow

---

# Create Graph

```ts
const graph=new StateGraph(AgentState)
```

Purpose

Creates a graph using the shared state.

Initially

```
Graph

(No Nodes)

(No Connections)
```

---

# addNode()

```ts
.addNode("supervisor",supervisorNode)
```

Registers

```
Supervisor Node
```

Syntax

```ts
addNode(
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
supervisorNode()
```

---

Another Node

```ts
.addNode("researcher",researcherStub)
```

Registers the Researcher.

Now the graph contains

```
Supervisor

Researcher
```

---

# addEdge()

```ts
.addEdge("__start__","supervisor")
```

Purpose

Defines where execution begins.

Workflow

```
START

↓

Supervisor
```

Every LangGraph workflow must have a starting point.

---

# addConditionalEdges()

```ts
.addConditionalEdges(
"supervisor",
routeAfterSupervisor,
{
researcher:"researcher",
[END]:END
}
)
```

This is one of the most important concepts in LangGraph.

Instead of always going to the same node,

the graph decides dynamically.

---

Parameters

### First

```
"supervisor"
```

Current node

---

### Second

```
routeAfterSupervisor
```

Routing function

It returns

```
researcher
```

or

```
END
```

---

### Third

```ts
{
researcher:"researcher",
[END]:END
}
```

Mapping table.

Meaning

If

```
routeAfterSupervisor()

↓

returns "researcher"

↓

Go to Researcher Node
```

If

```
returns END

↓

Stop Graph
```

---

Flow

```
Supervisor

↓

routeAfterSupervisor()

↓

Returns ?

│           │

END   researcher

│           │

▼           ▼

END    Researcher
```

---

# Loop Back

```ts
.addEdge("researcher","supervisor")
```

This is the most important line in the workflow.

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

The graph keeps looping until the Supervisor returns `END`.

---

# Compile

```ts
return graph.compile();
```

Purpose

Converts the graph definition into an executable workflow.

Before compile

```
Blueprint
```

After compile

```
Runnable Graph
```

---

# Complete Execution Flow

Initial State

```ts
{
task:"Write a Blog",
iterationCount:0,
nextAgent:"supervisor",
messages:[]
}
```

↓

START

↓

Supervisor

↓

Returns

```ts
nextAgent="researcher"
```

↓

Routing Function

↓

Researcher

↓

Researcher returns

```ts
messages:[
"Researcher did stub work"
]
```

↓

Loop Back

↓

Supervisor

↓

Iteration = 2

↓

Returns

```ts
nextAgent="END"
```

↓

Routing Function

↓

END

↓

Workflow Finished

---

# Graph Visualization

```
                 START
                   │
                   ▼
          +----------------+
          |  Supervisor    |
          +----------------+
                   │
                   │
        routeAfterSupervisor()
          │                 │
          ▼                 ▼
   +---------------+       END
   | Researcher    |
   +---------------+
          │
          │
          ▼
      Supervisor
```

---

# Important LangGraph Methods

| Method | Purpose |
|---------|----------|
| `StateGraph()` | Creates the workflow graph |
| `addNode()` | Registers a node (agent) |
| `addEdge()` | Connects two nodes |
| `addConditionalEdges()` | Routes dynamically based on state |
| `compile()` | Converts the graph into an executable workflow |

---

# Interview Questions

### What is StateGraph?

StateGraph is the core LangGraph class used to create workflows where multiple nodes share and update a common state.

---

### What is a Node?

A node is an individual unit of work (an agent or function) that reads the shared state, performs some task, and returns state updates.

---

### Why do we use addEdge()?

`addEdge()` creates a fixed connection between two nodes, defining the order of execution.

---

### Why do we use addConditionalEdges()?

`addConditionalEdges()` allows dynamic routing. Instead of always following the same path, the next node is chosen based on the current state.

---

### What is END?

`END` is a special LangGraph constant that terminates the workflow execution.

---

### Why do we use a Researcher Stub?

The stub lets us test the workflow and graph execution without integrating an actual LLM. It acts as a placeholder until the real researcher agent is implemented.

---

### Why do we compile the graph?

`compile()` transforms the graph definition into an executable object that can be invoked with an initial state.

---

# Key Takeaways

- `graph.ts` defines the complete workflow of the project.
- `StateGraph` creates a workflow that uses a shared state.
- Nodes represent individual agents.
- `addEdge()` creates fixed execution paths.
- `addConditionalEdges()` enables dynamic routing based on the current state.
- The Researcher Stub is a temporary placeholder used for testing.
- The edge from **Researcher → Supervisor** creates the workflow loop.
- The Supervisor controls when the graph ends by setting `nextAgent` to `END`.
- `compile()` produces the executable graph used by the application.