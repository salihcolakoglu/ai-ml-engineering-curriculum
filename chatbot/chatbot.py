"""
Simple Ollama Chatbot
AI/ML Engineering Training - Tier 1 Checkpoint 3
"""

import requests
import sys


def chat(prompt: str, model: str = "llama3.2") -> str:
    """Send a prompt to Ollama and return the response."""
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }
    
    try:
        response = requests.post(url, json=payload, timeout=60)
        response.raise_for_status()
        return response.json()["response"]
    except requests.exceptions.ConnectionError:
        return "Error: Ollama is not running. Start it with 'ollama serve'"
    except requests.exceptions.Timeout:
        return "Error: Request timed out"
    except Exception as e:
        return f"Error: {e}"


def main():
    """Main chat loop."""
    print("=" * 50)
    print("  Ollama Chatbot - Type 'quit' to exit")
    print("=" * 50)
    print()
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ["quit", "exit", "q"]:
                print("Goodbye!")
                break
            
            print("Bot: ", end="", flush=True)
            response = chat(user_input)
            print(response)
            print()
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()