
from rich.console import Console
from rich.table import Table

console = Console()


def display_message(message, style="green"):
    """Display a formatted terminal message."""
    console.print(message, style=style)


def display_table(title, columns, rows):
    """Display information in a formatted terminal table."""
    table = Table(title=title)

    for column in columns:
        table.add_column(column, style="cyan")

    for row in rows:
        table.add_row(*[str(value) for value in row])

    console.print(table)


def display_error(message):
    """Display an error message."""
    console.print(f"Error: {message}", style="bold red")
