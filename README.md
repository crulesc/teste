# Contatos

Banco de dados local (SQLite) para armazenar contatos com **nome** e **telefone**, com duas formas de acesso: linha de comando e interface web.

## Arquivos

- `contatos.db` — banco de dados SQLite (tabela `contatos`: `id`, `nome`, `telefone`). Criado automaticamente na primeira execução.
- `contatos.py` — script de linha de comando para gerenciar os contatos.
- `app.py` — servidor web (Flask) com interface no navegador para adicionar, editar e excluir contatos.

Ambos os arquivos usam o **mesmo** banco de dados (`contatos.db`).

## Requisitos

- Python 3.12 (instalado via winget em `C:\Users\Crules\AppData\Local\Programs\Python\Python312\python.exe`)
- Flask (instalado via `pip install flask`)

## Uso via linha de comando

```powershell
cd "d:\Servidor Crules\projeto teste"

python contatos.py add "Nome da Pessoa" "11999998888"
python contatos.py list
python contatos.py search "Nome"
python contatos.py update 1 --telefone "11888887777"
python contatos.py delete 1
```

## Uso via navegador (URL)

```powershell
cd "d:\Servidor Crules\projeto teste"
python app.py
```

Depois acesse: **http://localhost:5000**

Na página é possível adicionar, editar (direto nos campos + "Salvar") e excluir contatos, sem usar o terminal.

> O servidor é local: só funciona nesta máquina, não é acessível pela internet. Se o processo for encerrado ou o PC reiniciar, é preciso rodar `python app.py` novamente.
