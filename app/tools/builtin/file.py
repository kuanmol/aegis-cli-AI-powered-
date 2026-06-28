from app.tools.base import Tool

class FileTool(Tool):
    name = "file"
    description = "Reads files from disk"

    def run(self, input: str = "") -> str:
        try:
            with open(input.strip(), "r") as f:
                return f.read()
        except Exception as e:
            return str(e)