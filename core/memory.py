class MemoryManager:
    """Handles short-term and long-term memory for Friday."""
    def __init__(self):
        self.history = []

    def add_message(self, role: str, content: str):
        self.history.append({"role": role, "content": content})

    def get_context(self):
        return self.history
