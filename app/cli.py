import typer
from rich.console import Console

from app.llm.client import OllamaClient
from app.memory.store import MemoryStore

app = typer.Typer()
console = Console()


@app.command()
def main():
    llm = OllamaClient()
    memory = MemoryStore()
    console.print("\n[bold cyan]╭──────────────────────────────╮[/bold cyan]")
    console.print("[bold cyan]│ Aegis AI Terminal Assistant  │[/bold cyan]")
    console.print("[bold cyan]╰──────────────────────────────╯[/bold cyan]\n")

    while True:
        try:
            user_input = input("> ").strip()

            # ignore empty input
            if not user_input:
                continue

            # exit conditions
            if user_input.lower() in {"exit", "quit"}:
                console.print("[red]Exiting Aegis...[/red]")
                break

            # 1. store user message
            memory.add_user(user_input)

            # 2. send FULL memory to LLM
            response = llm.chat(memory.get())

            # 3. store assistant reply
            memory.add_assistant(response)

            console.print(f"[green]AI:[/green] {response}")

        except KeyboardInterrupt:
            console.print("\n[red]Interrupted. Type 'exit' to quit.[/red]")

        except Exception as e:
            console.print(f"[red]Error:[/red] {str(e)}")


if __name__ == "__main__":
    app()
