# Chapter 12: Connecting the React/Next.js Frontend with FastAPI

## Purpose

Until now, we have built a complete backend.

Our backend can

- Receive a task
- Execute LangGraph
- Return the final result

But there is one problem.

Only Postman or Swagger UI can call the API.

Real users need a graphical interface.

That is where React (or Next.js) comes in.

The frontend collects user input, sends it to FastAPI, waits for the response, and displays the result.

---

# Complete Architecture

```
                User

                  │

                  ▼

         React / Next.js

                  │

      HTTP POST Request

                  │

                  ▼

            FastAPI Server

                  │

                  ▼

            LangGraph Graph

                  │

                  ▼

              Supervisor

                  │

                  ▼

             Researcher

                  │

                  ▼

               Groq LLM

                  │

                  ▼

          Final Graph State

                  │

                  ▼

            JSON Response

                  │

                  ▼

         React Updates UI
```

---

# Why do we need a Frontend?

Without a frontend

```
User

↓

Postman

↓

FastAPI
```

Only developers can use it.

---

With a frontend

```
User

↓

Website

↓

FastAPI

↓

Result
```

Anyone can use it.

---

# Communication Method

React and FastAPI communicate using

```
HTTP Requests
```

Usually

```
POST
```

for sending tasks.

---

# Request Flow

```
User enters task

↓

React stores task

↓

Click Submit

↓

fetch()

↓

POST /run-task

↓

FastAPI

↓

LangGraph

↓

Response

↓

React updates screen
```

---

# Example Request

```
POST

/run-task
```

Request Body

```json
{
    "task":"Research LangGraph"
}
```

---

# Backend Processing

FastAPI receives

```python
{
    "task":"Research LangGraph"
}
```

↓

Creates initial state

↓

Runs

```python
compiled_graph.invoke()
```

↓

Returns

```json
{
    "messages":[
        "...",
        "..."
    ],
    "next_agent":"END"
}
```

---

# React Receives Response

```
Browser

↓

JSON

↓

JavaScript Object

↓

Display Output
```

---

# Example fetch()

```javascript
const response = await fetch(
    "http://localhost:8000/run-task",
    {
        method: "POST",

        headers: {
            "Content-Type": "application/json",
        },

        body: JSON.stringify({
            task: userTask,
        }),
    }
);
```

---

# Why JSON.stringify()?

JavaScript Object

```javascript
{
task:"Research"
}
```

cannot travel over HTTP.

It must become

```
JSON String
```

```
↓

HTTP

↓

Server
```

---

# Reading the Response

```javascript
const data = await response.json();
```

Now

```
data
```

contains

```javascript
{
messages: [...],

next_agent:"END",

iteration_count:2
}
```

---

# Updating React State

Example

```javascript
setResult(data);
```

React automatically updates the page.

---

# Complete Frontend Flow

```
User Types Task

↓

React State Updated

↓

Button Click

↓

fetch()

↓

FastAPI

↓

LangGraph

↓

Groq

↓

Response

↓

React State

↓

UI Updated
```

---

# Why use fetch()?

`fetch()` is JavaScript's built-in API for making HTTP requests.

Advantages

- Native
- Promise-based
- Lightweight
- No external library required

---

# Alternative

Many projects use

```
Axios
```

instead.

Example

```javascript
axios.post(...)
```

Both are correct.

---

# CORS Problem

If React runs on

```
localhost:3000
```

and FastAPI runs on

```
localhost:8000
```

the browser blocks requests.

Reason

```
Different Origins
```

This is called

```
CORS
```

---

# Solution

FastAPI provides

```
CORSMiddleware
```

Example

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:3000"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)
```

Now React can communicate with FastAPI.

---

# Future Improvement

Currently

```
invoke()
```

waits until the graph finishes.

User sees

```
Loading...
```

until completion.

Later

we'll use

```
stream()
```

to display intermediate progress.

Example

```
Supervisor Working...

↓

Researching...

↓

Coding...

↓

Reviewing...

↓

Finished
```

---

# Production Architecture

```
                Browser

                   │

                   ▼

             Next.js App

                   │

             HTTP Request

                   ▼

              FastAPI API

                   │

                   ▼

              LangGraph

                   │

                   ▼

               Groq LLM

                   │

                   ▼

              Final Result

                   │

                   ▼

             Next.js UI
```

---

# Advantages of Frontend + Backend Separation

Backend

- AI Logic
- LangGraph
- APIs
- Database

Frontend

- UI
- Forms
- Buttons
- Display Results

Each part has a single responsibility.

---

# Real Production Flow

```
User

↓

Next.js

↓

Authentication

↓

FastAPI

↓

LangGraph

↓

Memory

↓

Vector Database

↓

Groq

↓

Response

↓

Next.js
```

This is how most production AI applications work.

---

# Interview Questions

### Why do we need a frontend?

The frontend provides a graphical interface for users to interact with the AI system instead of using Postman or command-line tools.

---

### How does React communicate with FastAPI?

React sends HTTP requests (usually POST) to FastAPI endpoints and receives JSON responses.

---

### Why use JSON?

JSON is a lightweight, language-independent format that both JavaScript and Python understand.

---

### Why is `fetch()` used?

`fetch()` is the built-in JavaScript API for making asynchronous HTTP requests.

---

### What is CORS?

Cross-Origin Resource Sharing (CORS) is a browser security feature that blocks requests between different origins unless explicitly allowed.

---

### Why do we need CORSMiddleware?

It allows frontend applications hosted on a different origin (e.g., `localhost:3000`) to access the FastAPI backend (`localhost:8000`).

---

### Why separate frontend and backend?

Separating concerns makes the application easier to maintain, scale, and deploy independently.

---

# Key Takeaways

- React communicates with FastAPI using HTTP requests.
- Tasks are sent as JSON using POST requests.
- FastAPI invokes the LangGraph workflow and returns JSON.
- React updates its UI based on the response.
- CORS must be configured when frontend and backend run on different ports.
- `fetch()` is commonly used to communicate with REST APIs.
- This architecture follows modern full-stack AI application design.