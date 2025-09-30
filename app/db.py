from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from typing import Generator, List, Tuple

from .paths import DB_FILE, ensure_directories


CREATE_TABLE_SQL = (
	"""
	CREATE TABLE IF NOT EXISTS livros (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		titulo TEXT NOT NULL,
		autor TEXT NOT NULL,
		ano_publicacao INTEGER NOT NULL,
		preco REAL NOT NULL
	)
	"""
)


def initialize_database() -> None:
	ensure_directories()
	with sqlite3.connect(DB_FILE) as conn:
		conn.execute("PRAGMA journal_mode=WAL;")
		conn.execute(CREATE_TABLE_SQL)
		conn.commit()


@contextmanager
def db_connection() -> Generator[sqlite3.Connection, None, None]:
	ensure_directories()
	conn = sqlite3.connect(DB_FILE)
	try:
		yield conn
		conn.commit()
	finally:
		conn.close()


def create_livro(titulo: str, autor: str, ano_publicacao: int, preco: float) -> int:
	with db_connection() as conn:
		cursor = conn.execute(
			"INSERT INTO livros (titulo, autor, ano_publicacao, preco) VALUES (?, ?, ?, ?)",
			(titulo, autor, ano_publicacao, preco),
		)
		return int(cursor.lastrowid)


def list_livros() -> List[Tuple[int, str, str, int, float]]:
	with db_connection() as conn:
		rows = conn.execute(
			"SELECT id, titulo, autor, ano_publicacao, preco FROM livros ORDER BY id"
		).fetchall()
		return [(int(r[0]), str(r[1]), str(r[2]), int(r[3]), float(r[4])) for r in rows]


def find_by_autor(autor: str) -> List[Tuple[int, str, str, int, float]]:
	with db_connection() as conn:
		rows = conn.execute(
			"SELECT id, titulo, autor, ano_publicacao, preco FROM livros WHERE autor LIKE ? ORDER BY id",
			(f"%{autor}%",),
		).fetchall()
		return [(int(r[0]), str(r[1]), str(r[2]), int(r[3]), float(r[4])) for r in rows]


def update_preco(livro_id: int, novo_preco: float) -> bool:
	with db_connection() as conn:
		cursor = conn.execute(
			"UPDATE livros SET preco = ? WHERE id = ?",
			(novo_preco, livro_id),
		)
		return cursor.rowcount > 0


def delete_livro(livro_id: int) -> bool:
	with db_connection() as conn:
		cursor = conn.execute("DELETE FROM livros WHERE id = ?", (livro_id,))
		return cursor.rowcount > 0
