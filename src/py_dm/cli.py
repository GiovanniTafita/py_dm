from pathlib import Path

import typer
from rich.console import Console

from .downloader import download
from .models import DownloadTask

app = typer.Typer(help="py_dm — Download Manager CLI")
console = Console()


@app.command()
def main(
    url: str = typer.Option(..., "--url", "-u", help="URL du fichier à télécharger"),
    output: Path = typer.Option(
        Path("."), "--output", "-o", help="Dossier ou fichier de destination"
    ),
) -> None:
    """Télécharge un fichier depuis une URL."""
    task = DownloadTask(url=url, destination=output)

    console.print(f"[bold green]→ Téléchargement :[/] {task.url}")
    console.print(f"[bold green]→ Destination    :[/] {task.destination}")

    try:
        download(task)
        console.print(f"\n[bold green]✓ Terminé :[/] {task.destination}")
    except Exception as e:
        console.print(f"[bold red]✗ Erreur :[/] {e}")
        raise typer.Exit(code=1)
