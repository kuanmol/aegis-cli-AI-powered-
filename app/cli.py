import typer
import json

from rich.console import Console
from app.llm.client import OllamaClient
from app.memory.store import MemoryStore
from app.prompts.system import system_prompt
from app.tools.builtin.file import FileTool
from app.tools.builtin.system import SystemTool
from app.tools.registry import ToolRegistry

app = typer.Typer()
console = Console()


@app.command()
def main():
    llm = OllamaClient()
    memory = MemoryStore(system_prompt=system_prompt)
    registry = ToolRegistry()
    registry.register(SystemTool())
    registry.register(FileTool())

    console.print("\n[bold cyan]╭──────────────────────────────╮[/bold cyan]")
    console.print("[bold cyan]│ Aegis AI Terminal Assistant  │[/bold cyan]")
    console.print("[bold cyan]╰──────────────────────────────╯[/bold cyan]\n")

    while True:
        try:
            user_input = input("> ").strip()

            # exit conditions
            if user_input.lower() in {"exit", "quit"}:
                console.print("[red]Exiting Aegis...[/red]")
                break

            # 1. store user message
            memory.add_user(user_input)

            # 2. send FULL memory to LLM
            response = llm.chat(memory.get())

            # 3. try parse tool JSON
            try:
                data = json.loads(response)

                # TOOL CALL
                if "tool" in data:
                    tool = registry.get(data["tool"])

                    if tool:
                        result = tool.run(data.get("input", ""))

                        memory.add_user(f"Tool result: {result}")

                        final = llm.chat(memory.get())

                        memory.add_assistant(final)
                        console.print(f"[green]AI:[/green] {final}")
                        continue

                # NORMAL ANSWER
                answer = data.get("answer", response)

            except:
                answer = response

            memory.add_assistant(answer)

            console.print(f"[green]AI:[/green] {answer}")

        except KeyboardInterrupt:
            console.print("\n[red]Interrupted. Type 'exit' to quit.[/red]")

        except Exception as e:
            console.print(f"[red]Error:[/red] {str(e)}")


if __name__ == "__main__":
    app()
