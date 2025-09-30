from pathlib import Path

ROOT_DIR: Path = Path(__file__).resolve().parent.parent
DATA_DIR: Path = ROOT_DIR / "data"
BACKUPS_DIR: Path = ROOT_DIR / "backups"
EXPORTS_DIR: Path = ROOT_DIR / "exports"
DB_FILE: Path = DATA_DIR / "livraria.db"


def ensure_directories() -> None:
	DATA_DIR.mkdir(parents=True, exist_ok=True)
	BACKUPS_DIR.mkdir(parents=True, exist_ok=True)
	EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
