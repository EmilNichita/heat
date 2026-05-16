"""Console script for heat."""

import typer
from rich.console import Console

from heat import utils

app = typer.Typer()
console = Console()


@app.command()
def main():
    """Console script for heat."""
    console.print("Replace this message by putting your code into "
               "heat.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
