from __future__ import annotations

import csv
from pathlib import Path
from typing import List, Tuple

from .paths import EXPORTS_DIR, ensure_directories
from . import db
from .validation import validate_author, validate_price, validate_title, validate_year


EXPORT_FILE = EXPORTS_DIR / "livros_exportados.csv"
CSV_HEADERS = ["id", "titulo", "autor", "ano_publicacao", "preco"]


def export_to_csv() -> Path:
	ensure_directories()
	rows: List[Tuple[int, str, str, int, float]] = db.list_livros()
	EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
	with EXPORT_FILE.open("w", encoding="utf-8", newline="") as f:
		writer = csv.writer(f)
		writer.writerow(CSV_HEADERS)
		for row in rows:
			writer.writerow(row)
	return EXPORT_FILE


def import_from_csv(file_path: Path) -> int:
	"""Importa livros de um CSV, validando cabeçalho e dados.
	Retorna quantidade de registros importados.
	IDs do CSV são ignorados para evitar colisões; novos IDs são gerados.
	"""
	ensure_directories()
	file_path = Path(file_path)
	if not file_path.exists():
		raise FileNotFoundError(f"Arquivo CSV não encontrado: {file_path}")

	with file_path.open("r", encoding="utf-8", newline="") as f:
		reader = csv.reader(f)
		headers = next(reader, None)
		if headers is None or [h.strip() for h in headers] != CSV_HEADERS:
			raise ValueError("Cabeçalho CSV inválido. Esperado: " + ",".join(CSV_HEADERS))

		imported_count = 0
		for line_num, cols in enumerate(reader, start=2):
			if len(cols) != 5:
				continue
			_, titulo, autor, ano_publicacao, preco = cols
			try:
				year_int = int(ano_publicacao)
				price_f = float(preco)
			except Exception:
				continue

			ok_t, msg = validate_title(titulo)
			if not ok_t:
				continue
			ok_a, msg = validate_author(autor)
			if not ok_a:
				continue
			ok_y, msg = validate_year(year_int)
			if not ok_y:
				continue
			ok_p, msg = validate_price(price_f)
			if not ok_p:
				continue

			# Inserção sem ID para evitar duplicidade
			db.create_livro(titulo=titulo, autor=autor, ano_publicacao=year_int, preco=price_f)
			imported_count += 1

	return imported_count
