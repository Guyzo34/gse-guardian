"""Point d'entrée CLI de GSE Guardian (`gse`)."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from guardian.core.models import DetectionReport
from guardian.detectors import detect_stack

app = typer.Typer(
    name="gse",
    help="GSE Guardian — audit automatique d'applications avant mise en production.",
    no_args_is_help=True,
)
console = Console()
error_console = Console(stderr=True)


def _render_detect_report(report: DetectionReport) -> None:
    console.print(f"[bold]Chemin analysé[/] : {report.project_path}")

    detected = [d for d in report.detections if d.detected]
    not_detected = [d for d in report.detections if not d.detected]

    if detected:
        table = Table(title="Technologies détectées")
        table.add_column("Technologie", style="bold")
        table.add_column("Confiance")
        table.add_column("Preuve")
        for detection in detected:
            confidence = detection.confidence.value if detection.confidence else "-"
            table.add_row(detection.technology, confidence, "; ".join(detection.evidence))
        console.print(table)
    else:
        console.print("Aucune technologie détectée.")

    if not_detected:
        names = ", ".join(detection.technology for detection in not_detected)
        console.print(f"\n[dim]Technologies non détectées[/] : {names}")


@app.command()
def detect(
    path: Annotated[
        Path,
        typer.Argument(help="Chemin du projet local à analyser."),
    ] = Path("."),
    json_output: Annotated[
        bool,
        typer.Option("--json", help="Affiche le résultat au format JSON."),
    ] = False,
) -> None:
    """Détecte la stack technique du projet cible (lecture seule)."""
    project_path = path.expanduser().resolve()

    if not project_path.exists():
        error_console.print(f"Erreur : le chemin '{project_path}' n'existe pas.")
        raise typer.Exit(code=1)
    if not project_path.is_dir():
        error_console.print(f"Erreur : '{project_path}' n'est pas un dossier.")
        raise typer.Exit(code=1)

    report = detect_stack(project_path)

    if json_output:
        console.print_json(report.model_dump_json())
        return

    _render_detect_report(report)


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
