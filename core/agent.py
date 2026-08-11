from .memory import MemoryManager
from tools.registry import get_all_tools

class FridayAgent:
    def __init__(self):
        self.memory = MemoryManager()
        self.tools = get_all_tools()
        # Initialize LLM here...
        
    def process_input(self, user_input: str) -> str:
        self.memory.add_message("user", user_input)
        
        # In a real implementation, we would pass tools to the LLM and let it decide
        # For scaffolding, we just echo for now
        response = f"I received your command: {user_input}."
        self.memory.add_message("assistant", response)
        
        return response
