"""Point d'entrée CLI de GSE Guardian (`gse`)."""

from __future__ import annotations

import typer
from rich.console import Console

app = typer.Typer(
    name="gse",
    help="GSE Guardian — audit automatique d'applications avant mise en production.",
    no_args_is_help=True,
)
console = Console()


@app.command()
def detect() -> None:
    """Détecte la stack technique du projet cible."""
    console.print("Not implemented")


@app.command()
def audit() -> None:
    """Exécute les règles d'audit sur le projet cible."""
    console.print("Not implemented")


@app.command()
def doctor() -> None:
    """Vérifie que l'environnement GSE Guardian est correctement configuré."""
    console.print("Not implemented")


@app.command()
def version() -> None:
    """Affiche la version de GSE Guardian."""
    console.print("Not implemented")


if __name__ == "__main__":
    app()
