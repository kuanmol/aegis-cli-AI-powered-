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

            # exit
            if user_input.lower() in {"exit", "quit"}:
                console.print("[red]Exiting Aegis...[/red]")
                break

            # store user input
            memory.add_user(user_input)

            # call LLM ONCE
            response = llm.chat(memory.get())

            try:
                data = json.loads(response)

                # tool chaining
                if "steps" in data:
                    tool_results = []

                    for step in data["steps"]:
                        tool = registry.get(step["tool"])

                        if tool:
                            console.print(f"[yellow]Running tool:[/yellow] {step['tool']} ({step.get('input', '')})")
                            result = tool.run(step.get("input", ""))
                            tool_results.append({
                                "tool": step["tool"],
                                "result": result
                            })

                    # send tool results back
                    memory.add_user(f"Tool results: {tool_results}")

                    final = llm.chat(memory.get())

                    memory.add_assistant(final)
                    console.print(f"[green]AI:[/green] {final}")
                    continue

                # final output
                if "answer" in data:
                    answer = data["answer"]
                else:
                    answer = response

            except Exception:
                answer = response

            memory.add_assistant(answer)
            console.print(f"[green]AI:[/green] {answer}")

        except KeyboardInterrupt:
            console.print("\n[red]Interrupted. Type 'exit' to quit.[/red]")

        except Exception as e:
            console.print(f"[red]Error:[/red] {str(e)}")


if __name__ == "__main__":
    app()
