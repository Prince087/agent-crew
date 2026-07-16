# Chapter 11: Building the FastAPI Backend (`main.py`)

## File Location

```
backend/app/main.py
```

---

# Purpose

Until now, our LangGraph workflow could only be executed by running

```bash
python app/main.py
```

This works during development, but it has one major limitation.

Only Python can call the workflow.

A frontend application like React or Next.js cannot directly execute Python code.

To solve this, we expose our LangGraph workflow through a **REST API** using **FastAPI**.

Now any client (React, mobile app, Postman, or another backend) can send a task to our server and receive the result.

---

# Before FastAPI

```
Python Script

↓

invoke()

↓

Result
```

Only Python programs can use the graph.

---

# After FastAPI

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

↓

Frontend
```

Now any application can use the workflow.

---

# Complete Code

```python
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
from app.graph.graph import build_graph

app = FastAPI(title="Agent Crew API")
compiled_graph = build_graph()

class TaskRequest(BaseModel):
    task: str

@app.post("/run-task")
def run_task(request: TaskRequest):
    result = compiled_graph.invoke({
        "task": request.task,
        "messages": [],
        "next_agent": "supervisor",
        "iteration_count": 0,
    })
    return result

@app.get("/health")
def health():
    return {"status": "ok"}
```

---

# What is FastAPI?

FastAPI is a modern Python web framework used to build APIs.

It is designed to be

- Fast
- Lightweight
- Easy to use
- Automatically generates API documentation
- Supports asynchronous programming

FastAPI is widely used for AI and machine learning backends because it integrates naturally with Python.

---

# Why Do We Need an API?

Imagine we have a React frontend.

The browser cannot execute Python.

Instead, it sends an HTTP request.

```
React

↓

POST /run-task

↓

FastAPI

↓

LangGraph

↓

JSON Response

↓

React
```

---

# Import dotenv

```python
from dotenv import load_dotenv
```

Loads environment variables from

```
.env
```

Example

```
GROQ_API_KEY
```

Without this,

the LLM cannot authenticate with Groq.

---

# Import FastAPI

```python
from fastapi import FastAPI
```

Imports the FastAPI framework.

It is used to create the web server.

---

# Import BaseModel

```python
from pydantic import BaseModel
```

Used to validate incoming request data.

Instead of accepting random JSON,

FastAPI verifies the structure automatically.

---

# Import Graph

```python
from app.graph.graph import build_graph
```

Imports the compiled LangGraph workflow.

---

# Creating the FastAPI Application

```python
app = FastAPI(
    title="Agent Crew API"
)
```

Creates the web application.

Think of it as

```
Server

↓

Waiting for Requests
```

The title appears in the automatically generated API documentation.

---

# Compiling the Graph

```python
compiled_graph = build_graph()
```

Instead of rebuilding the graph for every request,

we compile it once when the server starts.

Advantages

- Faster responses
- Less memory usage
- Better performance

---

# Request Model

```python
class TaskRequest(BaseModel):
    task: str
```

This defines the expected request body.

The client must send

```json
{
    "task":"Research LangGraph"
}
```

If the client sends

```json
{
    "question":"Hello"
}
```

FastAPI automatically returns

```
422 Validation Error
```

because the required field

```
task
```

is missing.

---

# Why Use BaseModel?

Without validation,

someone could send

```json
{
    "task":12345
}
```

or

```json
{
    "hello":"world"
}
```

This would likely break the application.

With Pydantic,

FastAPI checks the data before your code runs.

---

# POST Endpoint

```python
@app.post("/run-task")
```

Creates an HTTP POST endpoint.

URL

```
POST

/run-task
```

Whenever a client sends a POST request,

FastAPI executes

```python
run_task()
```

---

# Why POST?

POST is used when sending data to the server.

Our client is sending

```
Task

↓

LangGraph
```

Therefore POST is the correct method.

---

# GET vs POST

GET

```
Read Data

Example

GET /users
```

POST

```
Send Data

Example

POST /run-task
```

PUT

```
Update Data
```

DELETE

```
Delete Data
```

---

# Endpoint Function

```python
def run_task(request: TaskRequest):
```

FastAPI automatically converts incoming JSON into a

```
TaskRequest
```

object.

Example request

```json
{
    "task":"Explain LangGraph"
}
```

becomes

```python
request.task
```

---

# Running the Graph

```python
result = compiled_graph.invoke(...)
```

Creates the initial shared state.

```python
{
    "task": request.task,
    "messages": [],
    "next_agent": "supervisor",
    "iteration_count": 0,
}
```

LangGraph begins execution from this state.

---

# Returning the Result

```python
return result
```

FastAPI automatically converts the Python dictionary into JSON.

Example

Python

```python
{
    "task":"Explain LangGraph"
}
```

Response

```json
{
    "task":"Explain LangGraph"
}
```

No manual conversion is required.

---

# Health Endpoint

```python
@app.get("/health")
```

Creates

```
GET /health
```

Purpose

Allows monitoring systems or load balancers to check whether the server is running.

---

Example Response

```json
{
    "status":"ok"
}
```

If this endpoint returns successfully,

the backend is healthy.

---

# Complete Request Lifecycle

```
React

↓

POST /run-task

↓

FastAPI

↓

Validate JSON

↓

Create TaskRequest

↓

Invoke LangGraph

↓

Supervisor

↓

Researcher

↓

END

↓

Return Final State

↓

JSON Response

↓

React
```

---

# API Architecture

```
+--------------------+

React / Next.js

+--------------------+

|

| HTTP POST

|

▼

+--------------------+

FastAPI

+--------------------+

|

|

▼

+--------------------+

LangGraph

+--------------------+

|

|

▼

+--------------------+

Groq LLM

+--------------------+

|

|

▼

Response

|

▼

React
```

---

# Example Request

```
POST /run-task
```

Body

```json
{
    "task":"Research LangGraph architecture"
}
```

---

# Example Response

```json
{
    "task":"Research LangGraph architecture",
    "messages":[
        "Supervisor: More research is required.",
        "Researcher did stub work"
    ],
    "next_agent":"END",
    "iteration_count":2
}
```

---

# Running the Server

Install Uvicorn

```bash
pip install uvicorn
```

Start the server

```bash
uvicorn app.main:app --reload
```

Explanation

```
app.main

↓

Python module

app

↓

FastAPI instance
```

---

# Interactive API Documentation

FastAPI automatically creates Swagger UI.

Open

```
http://localhost:8000/docs
```

You can

- Test endpoints
- Send requests
- View responses
- Read API documentation

without writing any frontend code.

---

# Why FastAPI is Popular for AI

- Built for Python
- Excellent performance
- Automatic request validation
- Automatic OpenAPI documentation
- Easy integration with LangGraph, LangChain, and ML models

---

# Interview Questions

### What is FastAPI?

FastAPI is a modern Python framework for building high-performance REST APIs with automatic validation and documentation.

---

### Why use FastAPI in this project?

FastAPI exposes the LangGraph workflow as an HTTP API, allowing external clients such as React, mobile apps, or Postman to execute the workflow.

---

### Why use `BaseModel` for requests?

`BaseModel` validates incoming JSON and converts it into Python objects, preventing invalid requests.

---

### Why use POST instead of GET for `/run-task`?

Because the client sends task data to the server. POST is designed for creating or processing resources with a request body.

---

### What does `/health` do?

It provides a simple endpoint to verify that the backend server is running correctly.

---

### Why compile the graph only once?

Compiling once during startup improves performance by avoiding unnecessary graph construction for every incoming request.

---

### What is Uvicorn?

Uvicorn is an ASGI server used to run FastAPI applications.

---

### What is Swagger UI?

Swagger UI is an automatically generated interactive API documentation page where developers can test endpoints directly from the browser.

---

# Key Takeaways

- FastAPI exposes the LangGraph workflow through REST APIs.
- `TaskRequest` validates incoming JSON requests.
- `/run-task` executes the LangGraph workflow.
- `/health` checks server availability.
- FastAPI automatically converts Python dictionaries into JSON responses.
- Uvicorn runs the FastAPI application.
- Swagger UI provides built-in API testing and documentation.
- This backend allows React, Next.js, mobile apps, and other clients to interact with the LangGraph workflow.