import requests

class OllamaClient:
    def __init__(self, model: str = "qwen3:4b"):
        self.model = model
        self.url = "http://localhost:11434/api/chat"

    def chat(self, message: str) -> str:
        payload = {
            "model": self.model,
            "messages": [
                {"role": "user", "content": message}
            ],
            "stream": False
        }

        res = requests.post(self.url, json=payload)
        return res.json()["message"]["content"]
