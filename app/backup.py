from __future__ import annotations

from datetime import datetime
from pathlib import Path
import shutil
from typing import List

from .paths import BACKUPS_DIR, DB_FILE, ensure_directories


BACKUP_PREFIX = "backup_livraria_"
BACKUP_EXT = ".db"
RETENTION = 5


def _timestamp() -> str:
	return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


def create_backup() -> Path:
	ensure_directories()
	BACKUPS_DIR.mkdir(parents=True, exist_ok=True)
	backup_name = f"{BACKUP_PREFIX}{_timestamp()}{BACKUP_EXT}"
	destination = BACKUPS_DIR / backup_name
	if DB_FILE.exists():
		shutil.copy2(DB_FILE, destination)
	else:
		# Se ainda não existir DB, cria-se um arquivo vazio para manter histórico coerente
		destination.touch()
	clean_old_backups()
	return destination


def list_backups() -> List[Path]:
	ensure_directories()
	return sorted(BACKUPS_DIR.glob(f"{BACKUP_PREFIX}*{BACKUP_EXT}"), key=lambda p: p.stat().st_mtime, reverse=True)


def clean_old_backups() -> None:
	backups = list_backups()
	for old in backups[RETENTION:]:
		try:
			old.unlink(missing_ok=True)
		except Exception:
			pass
