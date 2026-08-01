import sqlite3
from pathlib import Path

from flask import Flask, redirect, render_template_string, request, url_for

DB_PATH = Path(__file__).parent / "contatos.db"

app = Flask(__name__)


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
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


PAGE = """
<!doctype html>
<html lang="pt-br">
<head>
  <meta charset="utf-8">
  <title>Contatos</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 600px; margin: 40px auto; padding: 0 16px; }
    h1 { font-size: 1.5rem; }
    form.add { display: flex; gap: 8px; margin-bottom: 24px; }
    form.add input { flex: 1; padding: 8px; }
    form.add button { padding: 8px 16px; }
    table { width: 100%; border-collapse: collapse; }
    th, td { text-align: left; padding: 8px; border-bottom: 1px solid #ddd; }
    input[name="nome"], input[name="telefone"] { width: 100%; box-sizing: border-box; padding: 4px; }
    .acoes { display: flex; gap: 6px; }
    .acoes button { padding: 4px 10px; }
    .vazio { color: #666; }
  </style>
</head>
<body>
  <h1>Contatos</h1>

  <form class="add" method="post" action="{{ url_for('add') }}">
    <input name="nome" placeholder="Nome" required>
    <input name="telefone" placeholder="Telefone" required>
    <button type="submit">Adicionar</button>
  </form>

  {% if contatos %}
  <table>
    <tr><th>Nome</th><th>Telefone</th><th></th></tr>
    {% for c in contatos %}
    <tr>
      <form method="post" action="{{ url_for('update', id=c['id']) }}">
        <td><input name="nome" value="{{ c['nome'] }}"></td>
        <td><input name="telefone" value="{{ c['telefone'] }}"></td>
        <td class="acoes">
          <button type="submit">Salvar</button>
          <button type="submit" formaction="{{ url_for('delete', id=c['id']) }}" formnovalidate>Excluir</button>
        </td>
      </form>
    </tr>
    {% endfor %}
  </table>
  {% else %}
  <p class="vazio">Nenhum contato cadastrado.</p>
  {% endif %}
</body>
</html>
"""


@app.route("/")
def index():
    conn = get_connection()
    contatos = conn.execute("SELECT id, nome, telefone FROM contatos ORDER BY nome").fetchall()
    return render_template_string(PAGE, contatos=contatos)


@app.route("/add", methods=["POST"])
def add():
    nome = request.form["nome"].strip()
    telefone = request.form["telefone"].strip()
    if nome and telefone:
        conn = get_connection()
        conn.execute("INSERT INTO contatos (nome, telefone) VALUES (?, ?)", (nome, telefone))
        conn.commit()
    return redirect(url_for("index"))


@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    nome = request.form["nome"].strip()
    telefone = request.form["telefone"].strip()
    conn = get_connection()
    conn.execute("UPDATE contatos SET nome = ?, telefone = ? WHERE id = ?", (nome, telefone, id))
    conn.commit()
    return redirect(url_for("index"))


@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    conn = get_connection()
    conn.execute("DELETE FROM contatos WHERE id = ?", (id,))
    conn.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
