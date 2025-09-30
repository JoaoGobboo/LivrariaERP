from __future__ import annotations

from datetime import datetime
from typing import Tuple


def validate_title(title: str) -> Tuple[bool, str]:
	if not title or not title.strip():
		return False, "Título não pode ser vazio."
	return True, ""


def validate_author(author: str) -> Tuple[bool, str]:
	if not author or not author.strip():
		return False, "Autor não pode ser vazio."
	return True, ""


def validate_year(year: int) -> Tuple[bool, str]:
	current_year = datetime.now().year
	if not (1000 <= year <= current_year):
		return False, f"Ano de publicação deve estar entre 1000 e {current_year}."
	return True, ""


def validate_price(price: float) -> Tuple[bool, str]:
	if price <= 0:
		return False, "Preço deve ser um número positivo."
	# Verifica até 2 casas decimais
	if round(price, 2) != price:
		return False, "Preço deve ter no máximo 2 casas decimais."
	return True, ""
