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