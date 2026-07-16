# Chapter 1: Project Setup (Python + LangGraph + FastAPI)

# Project Name

**Agent Crew – Multi-Agent AI System using LangGraph**

---

# Project Goal

The goal of this project is to build a **multi-agent AI system** where multiple AI agents collaborate to solve a user's task.

Instead of sending one prompt to an LLM and getting one response, the task is divided among specialized agents.

For example:

- Supervisor → Decides what to do next.
- Researcher → Collects information.
- Writer → Generates content.
- Reviewer → Checks the output.
- Supervisor → Decides whether the task is complete or needs another iteration.

This architecture makes AI systems more modular, scalable, and easier to maintain.

---

# Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend programming language |
| FastAPI | Build REST APIs |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM framework |
| Groq | LLM Provider |
| dotenv | Store API keys securely |
| SQLite (Later) | Persistent checkpoints |
| MemorySaver (Later) | Resume workflows |
| React / Next.js (Later) | Frontend |
| Git & GitHub | Version control |

---

# Why Python?

Python is the most popular language for AI development because almost every AI framework supports it.

Advantages

- Easy syntax
- Huge AI ecosystem
- Excellent LangGraph support
- Fast development
- Large community

---

# Creating the Project

## Step 1

```bash
mkdir -p agent-crew/backend/app/graph
```

### Explanation

`mkdir`

Means

```
Make Directory
```

The `-p` option creates parent directories if they do not already exist.

Instead of creating folders one by one

```
agent-crew

↓

backend

↓

app

↓

graph
```

A single command creates everything.

Result

```
agent-crew/
└── backend/
    └── app/
        └── graph/
```

---

## Step 2

```bash
cd agent-crew/backend
```

### Explanation

`cd`

Means

```
Change Directory
```

Moves the terminal inside

```
backend/
```

All future commands execute from this folder.

---

# Creating a Virtual Environment

## Command

```bash
python -m venv venv
```

---

## What is a Virtual Environment?

A virtual environment is an isolated Python environment.

Every project gets its own

- Python packages
- Dependencies
- Versions

Without affecting other projects.

---

### Why do we need it?

Suppose

Project A requires

```
LangChain 0.2
```

Project B requires

```
LangChain 0.3
```

Without a virtual environment

Both projects would conflict.

With a virtual environment

```
Project A

↓

venv

↓

LangChain 0.2

-------------------

Project B

↓

venv

↓

LangChain 0.3
```

No conflicts occur.

---

# How does it work?

```
Windows

↓

Python

↓

Virtual Environment

↓

Packages

↓

Your Project
```

Every project has its own isolated packages.

---

# Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

---

## What happens after activation?

Terminal changes

Before

```
C:\Projects\agent-crew>
```

After

```
(venv) C:\Projects\agent-crew>
```

The `(venv)` indicates that the virtual environment is active.

---

# Installing Dependencies

Command

```bash
pip install fastapi uvicorn langgraph langchain langchain-groq python-dotenv
```

---

# What is pip?

`pip`

stands for

```
Preferred Installer Program
```

It installs Python packages from the Python Package Index (PyPI).

---

# Package 1: FastAPI

Purpose

Builds REST APIs.

Example

```
Frontend

↓

HTTP Request

↓

FastAPI

↓

LangGraph

↓

Response
```

FastAPI is known for:

- High performance
- Automatic API documentation
- Easy development
- Async support

---

# Package 2: Uvicorn

Purpose

Runs FastAPI applications.

Think of it as the web server.

Without Uvicorn

```
FastAPI Code

↓

Cannot receive requests
```

With Uvicorn

```
Browser

↓

Uvicorn

↓

FastAPI

↓

Response
```

Run the server

```bash
uvicorn app.main:app --reload
```

---

# Package 3: LangGraph

Purpose

Creates workflows between multiple AI agents.

Instead of

```
User

↓

LLM

↓

Answer
```

We build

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

Final Answer
```

LangGraph provides

- Nodes
- Edges
- State
- Loops
- Conditional Routing

---

# Package 4: LangChain

Purpose

Provides utilities for interacting with Large Language Models.

Includes

- Prompt Templates
- Messages
- Chat Models
- Tools
- Output Parsers

LangGraph is built on top of LangChain.

---

# Package 5: LangChain-Groq

Purpose

Connects LangChain to Groq's LLM API.

Architecture

```
Application

↓

LangChain

↓

Groq API

↓

Llama

↓

Response
```

---

# Package 6: python-dotenv

Purpose

Loads environment variables from a `.env` file.

Instead of writing

```python
api_key="abcdef123456"
```

Create

```
.env
```

```
GROQ_API_KEY=abcdef123456
```

Load

```python
load_dotenv()
```

Access

```python
os.getenv("GROQ_API_KEY")
```

Advantages

- Keeps API keys secure
- Prevents uploading secrets to GitHub
- Easy configuration

---

# Save Installed Packages

Command

```bash
pip freeze > requirements.txt
```

---

## What does it do?

`pip freeze`

Lists every installed package with its version.

Example

```
fastapi==0.116.1
langgraph==0.6.2
langchain==0.3.0
python-dotenv==1.0.1
```

The `>` operator redirects the output into

```
requirements.txt
```

---

# Why is requirements.txt important?

If another developer clones your project

They simply run

```bash
pip install -r requirements.txt
```

and all required packages are installed automatically.

This ensures everyone uses the same package versions.

---

# Recommended Project Structure

```
agent-crew/

│

├── backend/

│   ├── app/

│   │   ├── graph/

│   │   │   ├── state.py
│   │   │   ├── supervisor.py
│   │   │   └── graph.py

│   │   └── main.py

│   ├── venv/

│   ├── requirements.txt

│   └── .env

│

└── frontend/      (Later)
```

---

# Purpose of Each File

| File | Purpose |
|------|---------|
| state.py | Defines the shared state of the workflow |
| supervisor.py | Controls routing between agents |
| graph.py | Builds the LangGraph workflow |
| main.py | Entry point that executes the graph |
| .env | Stores API keys |
| requirements.txt | Stores Python dependencies |

---

# Development Workflow

```
Create Project

↓

Create Virtual Environment

↓

Activate Virtual Environment

↓

Install Packages

↓

Create Project Structure

↓

Write Code

↓

Run Project

↓

Deploy
```

---

# Common Commands

Create Virtual Environment

```bash
python -m venv venv
```

Activate (Windows)

```bash
venv\Scripts\activate
```

Install Packages

```bash
pip install fastapi uvicorn langgraph langchain langchain-groq python-dotenv
```

Save Dependencies

```bash
pip freeze > requirements.txt
```

Install from Requirements

```bash
pip install -r requirements.txt
```

Deactivate Virtual Environment

```bash
deactivate
```

---

# Common Mistakes

### Forgetting to Activate the Virtual Environment

Symptoms

```
ModuleNotFoundError
```

Solution

```bash
venv\Scripts\activate
```

---

### Forgetting requirements.txt

Other developers cannot install the correct package versions.

Always update it after installing new packages.

---

### Uploading .env to GitHub

Never upload API keys.

Always add `.env` to `.gitignore`

Example

```
venv/
__pycache__/
.env
```

---

# Interview Questions

### What is a Virtual Environment?

A virtual environment is an isolated Python environment that allows each project to have its own dependencies without affecting other projects.

---

### Why do we use pip?

`pip` is Python's package manager. It downloads and installs libraries from PyPI.

---

### Why do we use FastAPI?

FastAPI is used to build high-performance REST APIs that connect the frontend with the LangGraph backend.

---

### What is Uvicorn?

Uvicorn is an ASGI server that runs FastAPI applications and handles incoming HTTP requests.

---

### Why do we use LangGraph?

LangGraph manages the execution flow between multiple AI agents using nodes, edges, shared state, and conditional routing.

---

### Why do we use LangChain?

LangChain provides reusable components such as chat models, prompt templates, tools, and output parsers for building LLM applications.

---

### Why do we use dotenv?

dotenv loads environment variables from a `.env` file, allowing sensitive information such as API keys to remain outside the source code.

---

### What is requirements.txt?

It stores all Python dependencies and their versions so the project can be recreated consistently on another machine.

---

# Key Takeaways

- Python is the backend language for the project.
- FastAPI provides the API layer.
- Uvicorn runs the FastAPI server.
- LangGraph orchestrates the multi-agent workflow.
- LangChain provides LLM abstractions and utilities.
- LangChain-Groq connects the application to Groq-hosted language models.
- dotenv securely loads API keys from environment variables.
- Virtual environments isolate project dependencies.
- `requirements.txt` ensures reproducible environments.
- This setup prepares the foundation for building a scalable multi-agent AI system.

---------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------

