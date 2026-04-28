"""CLI entry: python -m pulse [--json]"""

from __future__ import annotations

import json

import typer
from rich.console import Console
from rich.table import Table

from pulse.checks import optional_env_hint, run_checks

console = Console()


def main(
    json_out: bool = typer.Option(False, "--json", help="Print JSON only"),
) -> None:
    """Run workspace health checks."""
    result = run_checks()
    hint = optional_env_hint()

    if json_out:
        payload = {
            "ok": result.ok,
            "python_version": result.python_version,
            "platform": result.platform_system,
            "detail": result.detail,
            "hint": hint,
        }
        typer.echo(json.dumps(payload, indent=2))
        raise typer.Exit(0 if result.ok else 1)

    table = Table(title="Workspace Pulse")
    table.add_column("Check", style="cyan")
    table.add_column("Result", style="green" if result.ok else "red")
    table.add_row("Python", result.python_version)
    table.add_row("Platform", result.platform_system)
    table.add_row("Status", result.detail)
    if hint:
        table.add_row("Note", hint)
    console.print(table)

    if not result.ok:
        raise typer.Exit(1)


if __name__ == "__main__":
    typer.run(main)
