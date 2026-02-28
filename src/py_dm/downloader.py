# src/py_dm/downloader.py
import urllib3
import certifi
import requests
import yt_dlp
import static_ffmpeg
from rich.progress import (
    BarColumn,
    DownloadColumn,
    Progress,
    TextColumn,
    TimeRemainingColumn,
    TransferSpeedColumn,
)
from rich.console import Console

from .models import DownloadTask

console = Console()

# Injecte ffmpeg dans le PATH automatiquement au premier appel
# weak=True = ne remplace pas si ffmpeg est déjà installé sur le système
static_ffmpeg.add_paths(weak=True)


# ─── Téléchargement HTTP direct ──────────────────────────────────────────────

def _make_request(url: str) -> requests.Response:
    try:
        response = requests.get(
            url, stream=True, timeout=30,
            verify=certifi.where(), allow_redirects=True,
        )
        response.raise_for_status()
        return response
    except requests.exceptions.SSLError:
        console.print("[yellow]⚠ Certificat SSL invalide — connexion non sécurisée (dev uniquement)[/]")
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        response = requests.get(
            url, stream=True, timeout=30,
            verify=False, allow_redirects=True,
        )
        response.raise_for_status()
        return response


def _download_http(task: DownloadTask) -> None:
    response = _make_request(task.url)
    task.file_size = int(response.headers.get("Content-Length", 0))

    if task.file_size == 0:
        console.print("[yellow]⚠ Taille du fichier inconnue — progression en octets[/]")

    progress = Progress(
        TextColumn("[bold blue]{task.fields[filename]}"),
        BarColumn(),
        DownloadColumn(),
        TransferSpeedColumn(),
        TimeRemainingColumn(),
    )

    with progress:
        task_id = progress.add_task(
            "download",
            total=task.file_size or None,
            filename=task.file_name,
        )
        with task.destination.open("wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    progress.update(task_id, advance=len(chunk))


# ─── Téléchargement via yt-dlp ───────────────────────────────────────────────

def _download_streaming(task: DownloadTask) -> None:
    progress = Progress(
        TextColumn("[bold blue]{task.fields[filename]}"),
        BarColumn(),
        DownloadColumn(),
        TransferSpeedColumn(),
        TimeRemainingColumn(),
    )

    with progress:
        task_id: int | None = None

        def progress_hook(d: dict) -> None:
            nonlocal task_id
            if d["status"] == "downloading":
                total = d.get("total_bytes") or d.get("total_bytes_estimate", 0)
                downloaded = d.get("downloaded_bytes", 0)
                filename = d.get("filename", task.file_name).split("/")[-1].split("\\")[-1]

                if task_id is None:
                    task_id = progress.add_task(
                        "download",
                        total=total or None,
                        filename=filename,
                    )
                else:
                    progress.update(task_id, completed=downloaded, total=total or None)

            elif d["status"] == "finished":
                if task_id is not None:
                    progress.update(task_id, completed=progress.tasks[task_id].total)

        ydl_opts = {
            "outtmpl": str(task.destination.parent / "%(title)s.%(ext)s"),
            "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
            "progress_hooks": [progress_hook],
            "quiet": True,
            "no_warnings": True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([task.url])


# ─── Point d'entrée unique ───────────────────────────────────────────────────

def download(task: DownloadTask) -> None:
    if task.is_streaming_site:
        console.print("[dim]→ Mode streaming détecté (yt-dlp)[/]")
        _download_streaming(task)
    else:
        _download_http(task)
