
SQL Assistant

A small CLI tool that uses a local LLM to convert natural-language questions into safe SQLite `SELECT` queries and run them against a chosen local database.

**Files**
- **Code:** [main.py](main.py) — CLI entrypoint that ties components together.
- **App:** [app/](app) — core modules: [app/generator.py](app/generator.py), [app/llm.py](app/llm.py), [app/validator.py](app/validator.py), [app/join_guard.py](app/join_guard.py), [app/executor.py](app/executor.py).
- **DB:** [db/init.sql](db/init.sql) — sample schema and seed data; [db/sample.db](db/sample.db) — example database file.

**Quick Start**

1. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install the Python dependency (Ollama client):

```bash
pip install ollama
```

3. (Optional) Initialize the sample database:

```bash
sqlite3 db/sample.db < db/init.sql
```

4. Run the assistant:

```bash
python main.py
```

**How it works**

- **Generate:** `app/generator.py` builds a prompt containing the database schema and user question, then calls the LLM via `app/llm.py` to produce a SQLite `SELECT` query.
- **Validate:** `app/validator.py` enforces that only `SELECT` queries are allowed and prevents dangerous keywords; join safety is checked by `app/join_guard.py` against declared foreign keys.
- **Execute:** `app/executor.py` runs the validated SQL on the chosen SQLite DB and returns results to the CLI.

**Dependencies**

- **Python:** 3.8+ recommended.
- **Python package:** `ollama` — required if you want to use the local Ollama client defined in `app/llm.py`.
- **Local model/runtime:** an Ollama daemon and the model referenced by `app/llm.py` (variable `MODEL_NAME`) must be available locally.