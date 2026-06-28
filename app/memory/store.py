from app.prompts.system import system_prompt


class MemoryStore:
    def __init__(self, system_prompt: str):
        self.messages = [
            {
                "role": "system",
                "content": system_prompt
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
