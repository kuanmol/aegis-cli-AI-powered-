import requests


class OllamaClient:
    def __init__(self, model: str = "qwen3:4b"):
        self.model = model
        self.url = "http://localhost:11434/api/chat"

    def chat(self, messages: list[dict]) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }

        res = requests.post(self.url, json=payload)
        data = res.json()

        if "message" in data:
            msg = data["message"]
            return msg.get("content") or msg.get("thinking") or ""

        if "error" in data:
            return f"Error: {data['error']}"

        return str(data)