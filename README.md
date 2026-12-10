# Python-3.12

Repositório de suporte e configuração para **Python 3.12** em IDEs, com foco em **VS Code**, **PyCharm** e ambientes modernos.

Python 3.12 é uma versão estável e muito recomendada para novos projetos.

---

## Conteúdo

- Instalação do Python 3.12
- Configuração no **VS Code**
- Configuração no **PyCharm**
- Exemplos com `venv`, `pyproject.toml` e `requirements.txt`
- `.python-version` para pyenv / asdf
- Boas práticas de ambiente virtual

---

## 1. Instalar o Python 3.12

### Opções recomendadas

| Forma | Como |
|-------|------|
| **python.org** | [Download oficial](https://www.python.org/downloads/release/python-3120/) |
| **pyenv** | `pyenv install 3.12` |
| **asdf** | `asdf install python 3.12` |
| **Windows (winget)** | `winget install Python.Python.3.12` |
| **Linux (deadsnakes / oficial)** | conforme a distro |
| **macOS (Homebrew)** | `brew install python@3.12` |

### Verificar

```bash
python3.12 --version
# Python 3.12.x
```

### Com pyenv (recomendado)

```bash
pyenv install 3.12
pyenv local 3.12   # usa o .python-version deste repo
```

---

## 2. Ambiente virtual (sempre use!)

```bash
python3.12 -m venv .venv

# Ativar
# Linux / macOS:
source .venv/bin/activate

# Windows:
.venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
# ou
pip install -e .
```

---

## 3. VS Code

1. Instale a extensão **Python** (Microsoft)
2. `Ctrl+Shift+P` → **Python: Select Interpreter**
3. Escolha o interpretador do `.venv` (ou o Python 3.12 do sistema)

Use o arquivo de exemplo em `examples/vscode/settings.json`.

Principais settings:

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.analysis.typeCheckingMode": "basic",
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff"
  }
}
```

---

## 4. PyCharm

1. **File → Settings → Project → Python Interpreter**
2. Adicione um interpretador existente ou crie um **Virtualenv** com Python 3.12
3. Marque como interpretador do projeto

Em projetos com `pyproject.toml`, o PyCharm detecta automaticamente na maioria dos casos.

---

## 5. Arquivos deste repositório

| Caminho | Descrição |
|---------|-----------|
| `examples/plain/` | Projeto simples com `main.py` + `requirements.txt` |
| `examples/pyproject/` | Projeto moderno com `pyproject.toml` |
| `examples/vscode/settings.json` | Configuração VS Code |
| `.python-version` | Define `3.12` para pyenv / asdf |
| `.gitignore` | Padrão Python |
| `LICENSE` | MIT |

---

## 6. Comandos úteis

```bash
# Criar venv
python3.12 -m venv .venv && source .venv/bin/activate

# Atualizar pip
pip install --upgrade pip

# Rodar o exemplo
python examples/plain/main.py

# Formatação / lint (se usar ruff)
pip install ruff
ruff check .
ruff format .
```

---

## Links úteis

- [Python 3.12 Release](https://www.python.org/downloads/release/python-3120/)
- [What's New in Python 3.12](https://docs.python.org/3.12/whatsnew/3.12.html)
- [pyenv](https://github.com/pyenv/pyenv)
- [VS Code Python](https://code.visualstudio.com/docs/languages/python)
- [PyCharm](https://www.jetbrains.com/pycharm/)

---

Feito para facilitar o suporte a Python 3.12 em projetos e IDEs. Contribuições são bem-vindas!
