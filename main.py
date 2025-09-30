from __future__ import annotations

from pathlib import Path

from app.paths import ensure_directories
from app import db
from app.backup import create_backup
from app.csv_io import export_to_csv, import_from_csv
from app.validation import validate_author, validate_price, validate_title, validate_year


MENU = (
	"""
=== SISTEMA DE GERENCIAMENTO DE LIVRARIA ===

1. Adicionar novo livro
2. Exibir todos os livros
3. Atualizar preço de um livro
4. Remover um livro
5. Buscar livros por autor
6. Exportar dados para CSV
7. Importar dados de CSV
8. Fazer backup do banco de dados
9. Sair

Escolha uma opção: 
"""
)


def input_nonempty(prompt: str) -> str:
	while True:
		value = input(prompt).strip()
		if value:
			return value
		print("Entrada inválida. Tente novamente.")


def main() -> None:
	ensure_directories()
	db.initialize_database()
	while True:
		choice = input(MENU).strip()
		if choice == "1":
			# CREATE
			titulo = input_nonempty("Título: ")
			autor = input_nonempty("Autor: ")
			try:
				ano_publicacao = int(input_nonempty("Ano de Publicação: "))
				preco = float(input_nonempty("Preço: "))
			except Exception:
				print("Valores numéricos inválidos.")
				continue

			ok, msg = validate_title(titulo)
			if not ok:
				print(msg)
				continue
			ok, msg = validate_author(autor)
			if not ok:
				print(msg)
				continue
			ok, msg = validate_year(ano_publicacao)
			if not ok:
				print(msg)
				continue
			ok, msg = validate_price(preco)
			if not ok:
				print(msg)
				continue

			backup_path = create_backup()
			new_id = db.create_livro(titulo, autor, ano_publicacao, preco)
			print(f"✓ Backup criado: {backup_path.name}")
			print(f"✓ Livro adicionado com sucesso! ID: {new_id}")

		elif choice == "2":
			# READ all
			rows = db.list_livros()
			if not rows:
				print("Nenhum livro cadastrado.")
			else:
				for r in rows:
					print(f"ID: {r[0]} | {r[1]} | {r[2]} | {r[3]} | R$ {r[4]:.2f}")

		elif choice == "3":
			# UPDATE price
			try:
				livro_id = int(input_nonempty("ID do livro: "))
				novo_preco = float(input_nonempty("Novo preço: "))
			except Exception:
				print("Valores numéricos inválidos.")
				continue
			ok, msg = validate_price(novo_preco)
			if not ok:
				print(msg)
				continue
			backup_path = create_backup()
			updated = db.update_preco(livro_id, novo_preco)
			print(f"✓ Backup criado: {backup_path.name}")
			print("✓ Preço atualizado." if updated else "ID não encontrado.")

		elif choice == "4":
			# DELETE
			try:
				livro_id = int(input_nonempty("ID do livro: "))
			except Exception:
				print("ID inválido.")
				continue
			backup_path = create_backup()
			deleted = db.delete_livro(livro_id)
			print(f"✓ Backup criado: {backup_path.name}")
			print("✓ Livro removido." if deleted else "ID não encontrado.")

		elif choice == "5":
			# SEARCH by author
			autor = input_nonempty("Digite o nome do autor: ")
			rows = db.find_by_autor(autor)
			if not rows:
				print("Nenhum livro encontrado.")
			else:
				print("Livros encontrados:")
				for r in rows:
					print(f"ID: {r[0]} | {r[1]} | {r[2]} | {r[3]} | R$ {r[4]:.2f}")

		elif choice == "6":
			# EXPORT CSV
			path = export_to_csv()
			print(f"✓ Exportado para: {path}")

		elif choice == "7":
			# IMPORT CSV
			path_str = input_nonempty("Caminho do CSV: ")
			try:
				path = Path(path_str)
				backup_path = create_backup()
				count = import_from_csv(path)
				print(f"✓ Backup criado: {backup_path.name}")
				print(f"✓ {count} registro(s) importado(s).")
			except Exception as e:
				print(f"Erro na importação: {e}")

		elif choice == "8":
			# MANUAL BACKUP
			backup_path = create_backup()
			print(f"✓ Backup criado: {backup_path.name}")

		elif choice == "9":
			print("Saindo...")
			break
		else:
			print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
	main()
