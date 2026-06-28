class MemoryStore:
    def __init__(self):
        self.messages = [
            {
                "role": "system",
                "content": "You are Aegis, a Linux terminal assistant."
            }
        ]

    def add_user(self, text: str):
        self.messages.append({
            "role": "user",
            "content": text
        })

    def add_assistant(self, text: str):
        self.messages.append({
            "role": "assistant",
            "content": text
        })

    def get(self):
        return self.messages