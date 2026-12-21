from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import AIMessageChunk, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool

# Load GOOGLE_API_KEY from .env
load_dotenv()

#Tools to be use by AI to perform task.
@tool
def add(a: float, b: float) -> str:
    " add two numbers"
    print("Tool has been called. ")
    return f"The sum of {a} and {b} is {a+b}"
@tool
def subs(a: float, b: float) -> str:
    "substracte two numbers"
    print("Tool has been called. ")
    return f"The sum of {a} and {b} is {a+b}"

@tool 
def greet(name:str) -> str:
    "greeting the user"
    print("Tool has been called. ")
    return f"Hii! Nice to meet you {name}"

def main():
    #model access
    model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    agent_executor = create_agent(model, tools=[add,subs,greet])

    print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
    print("You can ask me to perform calculations or chat with me.")
    
    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() == "quit":
            break

        print("\nAssistant: ", end="")
        try:
            for token, metadata in agent_executor.stream(
                {"messages": [HumanMessage(content=user_input)]},
                stream_mode="messages",
            ):
                if (
                    isinstance(metadata, dict)
                    and metadata.get("langgraph_node") == "model"
                    and isinstance(token, AIMessageChunk)
                    and token.text
                ):
                    print(token.text, end="")
        except Exception as exc:
            print(f"\nRequest failed: {exc}")

        print()


if __name__ == "__main__":
    main()
