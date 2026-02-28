# src/py_dm/models.py
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class DownloadTask:
    url: str
    destination: Path
    file_name: str = field(default="", init=False)
    file_size: int = field(default=0, init=False)

    def __post_init__(self) -> None:
        self.file_name = self.url.split("/")[-1].split("?")[0] or "download"
        if self.destination.is_dir():
            self.destination = self.destination / self.file_name

    @property
    def is_streaming_site(self) -> bool:
        """Détecte si l'URL vient d'un site qui nécessite yt-dlp."""
        streaming_domains = (
            "youtube.com", "youtu.be", "vimeo.com",
            "dailymotion.com", "twitch.tv", "twitter.com",
            "instagram.com", "tiktok.com", "facebook.com",
        )
        return any(domain in self.url for domain in streaming_domains)
