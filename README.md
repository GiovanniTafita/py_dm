# py_dm — Python Download Manager

Un gestionnaire de téléchargement en ligne de commande, rapide et portable,
avec barre de progression en temps réel. Supporte les fichiers directs (HTTP/HTTPS)
ainsi que YouTube et +1000 sites de streaming.

## Fonctionnalités

- Téléchargement de fichiers via URL directe (HTTP/HTTPS)
- Téléchargement de vidéos YouTube et sites de streaming (via `yt-dlp`)
- Barre de progression en temps réel : vitesse, taille, temps restant
- Détection automatique du type de source (fichier direct vs streaming)
- `ffmpeg` embarqué — aucune installation système requise
- Fallback SSL pour les environnements avec certificats non standards

## Prérequis

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) — gestionnaire de projet Python

## Installation

```bash
# Cloner le projet
git clone https://github.com/ton-user/py_dm.git
cd py_dm

# Installer les dépendances (crée automatiquement le venv)
uv sync

# Installer en mode développement
uv pip install -e .
```

## Utilisation

```bash
# Télécharger un fichier direct
uv run py_dm --url "https://speed.hetzner.de/100MB.bin"

# Télécharger une vidéo YouTube
uv run py_dm --url "https://www.youtube.com/watch?v=kDQOi8GVjXE"

# Spécifier un dossier de destination
uv run py_dm --url "https://www.youtube.com/watch?v=kDQOi8GVjXE" --output "./downloads"

# Aide
uv run py_dm --help
```

### Options

| Option | Raccourci | Description | Défaut |
|--------|-----------|-------------|--------|
| `--url` | `-u` | URL du fichier à télécharger | *Requis* |
| `--output` | `-o` | Dossier ou chemin de destination | `.` (dossier courant) |

### Exemple de sortie

```
→ Téléchargement : https://www.youtube.com/watch?v=kDQOi8GVjXE
→ Destination    : ./downloads
→ Mode streaming détecté (yt-dlp)

 Titre de la vidéo.mp4 ━━━━━━━━━━━━━━━━━━━━━━ 45.2/128.4 MB 3.2 MB/s 0:00:26

✓ Terminé : ./downloads/Titre de la vidéo.mp4
```

## Structure du Projet

```
py_dm/
├── src/
│   └── py_dm/
│       ├── __init__.py        # Version et exports
│       ├── __main__.py        # Point d'entrée (python -m py_dm)
│       ├── cli.py             # Interface CLI (Typer)
│       ├── downloader.py      # Logique de téléchargement
│       └── models.py          # Structures de données
├── tests/
│   ├── __init__.py
│   └── test_downloader.py
├── pyproject.toml
├── README.md
└── .gitignore
```

## Développement

```bash
# Lancer les tests
uv run pytest tests/ -v --cov=src/

# Linter & formatage
uv run ruff check src/ --fix
uv run ruff format src/

# Vérification des types
uv run mypy src/
```

## Dépendances Principales

| Package | Rôle |
|---------|------|
| `requests` | Téléchargement HTTP/HTTPS |
| `yt-dlp` | Téléchargement YouTube et sites streaming |
| `rich` | Barre de progression et affichage terminal |
| `typer` | Interface CLI |
| `static-ffmpeg` | Binaires ffmpeg embarqués (fusion audio/vidéo) |

## Sites Supportés

**Fichiers directs** : tout lien HTTP/HTTPS vers un fichier (`.zip`, `.mp4`, `.bin`, etc.)

**Streaming** : YouTube, Vimeo, Dailymotion, Twitch, Twitter/X, Instagram, TikTok, Facebook
et +1000 autres sites supportés par `yt-dlp`.

## Roadmap

- [ ] Téléchargement multi-thread pour fichiers directs
- [ ] Mise en pause et reprise des téléchargements
- [ ] Téléchargements multiples en parallèle
- [ ] Sélection de la qualité vidéo (`--quality 1080p`)
- [ ] Téléchargement audio uniquement (`--audio-only`)
- [ ] Historique des téléchargements

## Licence

MIT — voir [LICENSE](LICENSE)
