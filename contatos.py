import argparse
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "contatos.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS contatos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT NOT NULL
        )
        """
    )
    return conn


def add(nome, telefone):
    conn = get_connection()
    conn.execute("INSERT INTO contatos (nome, telefone) VALUES (?, ?)", (nome, telefone))
    conn.commit()
    print(f"Contato adicionado: {nome} - {telefone}")


def list_all():
    conn = get_connection()
    rows = conn.execute("SELECT id, nome, telefone FROM contatos ORDER BY nome").fetchall()
    if not rows:
        print("Nenhum contato cadastrado.")
        return
    for id_, nome, telefone in rows:
        print(f"{id_}: {nome} - {telefone}")


def update(id_, nome=None, telefone=None):
    conn = get_connection()
    row = conn.execute("SELECT nome, telefone FROM contatos WHERE id = ?", (id_,)).fetchone()
    if row is None:
        print(f"Contato com id {id_} não encontrado.")
        return
    novo_nome = nome if nome is not None else row[0]
    novo_telefone = telefone if telefone is not None else row[1]
    conn.execute(
        "UPDATE contatos SET nome = ?, telefone = ? WHERE id = ?",
        (novo_nome, novo_telefone, id_),
    )
    conn.commit()
    print(f"Contato {id_} atualizado: {novo_nome} - {novo_telefone}")


def delete(id_):
    conn = get_connection()
    cur = conn.execute("DELETE FROM contatos WHERE id = ?", (id_,))
    conn.commit()
    if cur.rowcount == 0:
        print(f"Contato com id {id_} não encontrado.")
    else:
        print(f"Contato {id_} removido.")


def search(termo):
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, nome, telefone FROM contatos WHERE nome LIKE ? OR telefone LIKE ? ORDER BY nome",
        (f"%{termo}%", f"%{termo}%"),
    ).fetchall()
    if not rows:
        print("Nenhum contato encontrado.")
        return
    for id_, nome, telefone in rows:
        print(f"{id_}: {nome} - {telefone}")


def main():
    parser = argparse.ArgumentParser(description="Gerenciador de contatos (nome e telefone)")
    sub = parser.add_subparsers(dest="comando", required=True)

    p_add = sub.add_parser("add", help="Adicionar contato")
    p_add.add_argument("nome")
    p_add.add_argument("telefone")

    sub.add_parser("list", help="Listar todos os contatos")

    p_update = sub.add_parser("update", help="Atualizar contato")
    p_update.add_argument("id", type=int)
    p_update.add_argument("--nome")
    p_update.add_argument("--telefone")

    p_delete = sub.add_parser("delete", help="Remover contato")
    p_delete.add_argument("id", type=int)

    p_search = sub.add_parser("search", help="Buscar contato por nome ou telefone")
    p_search.add_argument("termo")

    args = parser.parse_args()

    if args.comando == "add":
        add(args.nome, args.telefone)
    elif args.comando == "list":
        list_all()
    elif args.comando == "update":
        update(args.id, args.nome, args.telefone)
    elif args.comando == "delete":
        delete(args.id)
    elif args.comando == "search":
        search(args.termo)


if __name__ == "__main__":
    main()
