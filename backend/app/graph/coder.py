from langchain_groq import ChatGroq
from app.graph.state import AgentState
from app.graph.code_tool import execute_python_code

coder_llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

CODER_PROMPT = """You are a coding agent. Based on the task and research below, write a short
Python script that accomplishes the task. Use only built-in Python (no external libraries,
no file I/O, no imports) since it runs in a restricted sandbox. Use print() to output results.

Task: {task}

Context so far:
{context}

Respond with ONLY the Python code, no explanation, no markdown fences.
"""

def coder_node(state: AgentState) -> dict:
    context = "\n".join(state["messages"][-3:]) if state["messages"] else "No prior context."

    print(f"[Coder] generating code for: {state['task']}")

    prompt = CODER_PROMPT.format(task=state["task"], context=context)
    response = coder_llm.invoke(prompt)
    code = response.content.strip()

    # Strip markdown fences if the model added them anyway
    if code.startswith("```"):
        code = code.split("```")[1]
        code = code.replace("python", "", 1).strip()

    print(f"[Coder] generated code:\n{code}")

    execution_result = execute_python_code(code)
    print(f"[Coder] execution result: {execution_result}")

    return {
        "messages": [f"Coder wrote and ran code. Output: {execution_result}"],
    }