from rich.console import Console
from rich.panel import Panel

console = Console()

AGENT_COLORS = {
    "Product Manager":    "bold blue",
    "Software Engineer":  "bold green",
    "UX/UI Designer":     "bold magenta",
    "Data Analyst":       "bold yellow",
    "Operations Manager": "bold cyan",
}

class Display:
    def meeting_header(self, meeting_type: str, topic: str):
        console.print()
        console.rule(f"[bold white]{meeting_type}[/bold white]", style="white")
        console.print(Panel(
            f"[italic]{topic}[/italic]",
            title="📋 Topic", border_style="white"
        ))
        console.print()

    def agent_speak(self, name: str, role: str, message: str,
                    is_host: bool = False, is_final: bool = False):
        color = AGENT_COLORS.get(role, "white")
        suffix = " 👑 HOST" if is_host else ""
        suffix += " ✅ FINAL DECISION" if is_final else ""
        console.print(Panel(
            message,
            title=f"[{color}]{name}[/{color}] | [dim]{role}[/dim]{suffix}",
            border_style=color.replace("bold ", ""),
            padding=(1, 2)
        ))

    def round_header(self, round_num: int):
        console.print(f"\n[bold white]── Round {round_num} ──[/bold white]\n")

    def task_header(self, agent_name: str, task: str):
        console.print()
        console.rule(f"[bold white]Task → {agent_name}[/bold white]")
        console.print(f"[italic dim]{task}[/italic dim]\n")

    def system_message(self, message: str):
        console.print(f"\n[bold white]🔧 SYSTEM:[/bold white] {message}\n")