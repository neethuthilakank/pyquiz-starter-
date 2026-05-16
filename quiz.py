import time
import random
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, BarColumn, TextColumn
from rich.prompt import Prompt
from rich.text import Text
from rich import box

console = Console()

QUESTIONS = [
    {
        "question": "What does CPU stand for?",
        "choices": ["A) Central Processing Unit", "B) Core Power Unit", "C) Computer Program Utility", "D) Central Program Updater"],
        "answer": "A",
        "fact": "CPUs are often called the 'brain' of a computer."
    },
    {
        "question": "Which language is known as the 'language of the web'?",
        "choices": ["A) Python", "B) Java", "C) JavaScript", "D) C++"],
        "answer": "C",
        "fact": "JavaScript runs in every modern browser natively."
    },
    {
        "question": "What is 2 to the power of 10?",
        "choices": ["A) 512", "B) 1024", "C) 2048", "D) 256"],
        "answer": "B",
        "fact": "1024 bytes = 1 Kilobyte (KB)."
    },
    {
        "question": "Which data structure uses LIFO order?",
        "choices": ["A) Queue", "B) Tree", "C) Stack", "D) Graph"],
        "answer": "C",
        "fact": "LIFO = Last In, First Out. Like a stack of plates."
    },
    {
        "question": "What symbol starts a comment in Python?",
        "choices": ["A) //", "B) /*", "C) --", "D) #"],
        "answer": "D",
        "fact": "Python uses # for single-line comments."
    },
]


def show_title():
    title = Text()
    title.append("⚡ ", style="yellow")
    title.append("PYQUIZ STARTER", style="bold cyan")
    title.append(" ⚡", style="yellow")
    console.print(Panel(title, border_style="bright_blue", padding=(1, 4)))
    console.print()


def ask_question(index: int, q: dict) -> bool:
    console.rule(f"[bold yellow]Question {index + 1} of {len(QUESTIONS)}")
    console.print()

    console.print(Panel(
        f"[bold white]{q['question']}",
        border_style="cyan",
        padding=(1, 2)
    ))

    for choice in q["choices"]:
        console.print(f"  [dim cyan]{choice}[/dim cyan]")

    console.print()
    answer = Prompt.ask("[bold green]Your answer[/bold green] [dim](A/B/C/D)[/dim]").upper().strip()

    correct = answer == q["answer"]
    if correct:
        console.print(Panel("[bold green]✓ Correct![/bold green]", border_style="green"))
    else:
        console.print(Panel(
            f"[bold red]✗ Wrong![/bold red]  Correct answer: [bold yellow]{q['answer']}[/bold yellow]",
            border_style="red"
        ))

    console.print(f"[italic dim]💡 {q['fact']}[/italic dim]")
    console.print()
    time.sleep(1)
    return correct


def show_results(score: int, total: int, time_taken: float):
    console.rule("[bold magenta]Results")
    console.print()

    pct = score / total
    if pct == 1.0:
        grade, color = "PERFECT!", "bright_green"
    elif pct >= 0.8:
        grade, color = "Excellent", "green"
    elif pct >= 0.6:
        grade, color = "Good", "yellow"
    elif pct >= 0.4:
        grade, color = "Keep Practicing", "orange3"
    else:
        grade, color = "Better Luck Next Time", "red"

    table = Table(box=box.ROUNDED, border_style="bright_blue", show_header=False, padding=(0, 2))
    table.add_column("Label", style="dim", width=20)
    table.add_column("Value", style="bold")

    table.add_row("Score", f"[{color}]{score} / {total}[/{color}]")
    table.add_row("Percentage", f"[{color}]{pct:.0%}[/{color}]")
    table.add_row("Time Taken", f"{time_taken:.1f}s")
    table.add_row("Grade", f"[{color}]{grade}[/{color}]")

    console.print(table)
    console.print()

    with Progress(
        TextColumn("[bold]Score:[/bold]"),
        BarColumn(bar_width=40, complete_style=color),
        TextColumn(f"[{color}]{pct:.0%}[/{color}]"),
        console=console,
        transient=False,
    ) as progress:
        task = progress.add_task("", total=total)
        for _ in range(score):
            progress.advance(task)
            time.sleep(0.08)

    console.print()


def main():
    show_title()
    name = Prompt.ask("[bold cyan]Enter your name[/bold cyan]")
    console.print(f"\n[bold]Welcome, [cyan]{name}[/cyan]! Get ready...[/bold]\n")
    time.sleep(1)

    questions = random.sample(QUESTIONS, len(QUESTIONS))
    score = 0
    start = time.time()

    for i, q in enumerate(questions):
        if ask_question(i, q):
            score += 1

    elapsed = time.time() - start
    show_results(score, len(QUESTIONS), elapsed)
    console.print(f"[dim]Thanks for playing, {name}! Run again to shuffle questions.[/dim]\n")


if __name__ == "__main__":
    main()
