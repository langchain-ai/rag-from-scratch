import os
import sys
from dotenv import load_dotenv
from langchain.agents import create_agent

# Ensure parent directory is in sys.path to access morocco_rag
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from morocco_rag import create_translation_tool

# Load environment variables from .env
load_dotenv()

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

def main():
    model = os.getenv("LANGCHAIN_MODEL", "openai:gpt-4o")

    if model.startswith("openai:") and not os.getenv("OPENAI_API_KEY"):
        print("OPENAI_API_KEY is not set in environment or langchain-agent/.env.", file=sys.stderr)
        print("Please edit langchain-agent/.env and set your OPENAI_API_KEY.", file=sys.stderr)
        sys.exit(1)
    elif model.startswith("anthropic:") and not os.getenv("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY is not set in environment or langchain-agent/.env.", file=sys.stderr)
        print("Please edit langchain-agent/.env and set your ANTHROPIC_API_KEY.", file=sys.stderr)
        sys.exit(1)

    print(f"Initializing agent with model: {model}")
    morocco_translate_tool = create_translation_tool()

    agent = create_agent(
        model=model,
        tools=[get_weather, morocco_translate_tool],
        system_prompt=(
            "You are an assistant specialized in Moroccan digital, legal, and AI policies. "
            "You have access to tools including a translation tool for Moroccan French and Arabic documents."
        ),
    )

    prompt = sys.argv[1] if len(sys.argv) > 1 else "Translate into English: Dahir n° 1-09-15 portant promulgation de la loi n° 09-08 relative à la protection des données à caractère personnel."
    print(f"Sending prompt: \"{prompt}\"\n")
    result = agent.invoke(
        {"messages": [{"role": "user", "content": prompt}]}
    )
    
    last_message = result["messages"][-1]
    print("Agent Response:")
    if hasattr(last_message, "content_blocks") and last_message.content_blocks:
        print(last_message.content_blocks)
    else:
        print(last_message.content)

if __name__ == "__main__":
    main()
