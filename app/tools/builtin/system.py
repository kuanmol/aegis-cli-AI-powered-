import os
import subprocess
from app.tools.base import Tool

class SystemTool(Tool):
    name = "system"
    description = "Runs basic system commands like pwd, whoami"

    def run(self, input: str = "") -> str:
        cmd = input.strip()

        if cmd == "pwd":
            return os.getcwd()

        if cmd == "whoami":
            return subprocess.getoutput("whoami")

        if cmd == "ls":
            return subprocess.getoutput("ls")

        return "Unknown system command"