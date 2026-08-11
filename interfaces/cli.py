import sys
import os

# Add the parent directory to the path so we can import from core and tools
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.agent import FridayAgent

def run_cli():
    print("Welcome to Friday CLI. Type 'exit' to quit.")
    agent = FridayAgent()
    
    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Friday shutting down.")
                break
                
            response = agent.process_input(user_input)
            print(f"\nFriday: {response}")
            
        except KeyboardInterrupt:
            print("\nFriday shutting down.")
            break
