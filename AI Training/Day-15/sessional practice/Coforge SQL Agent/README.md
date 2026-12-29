# Coforge SQL Agent

A command-line SQL assistant that uses CrewAI to answer questions about a local
SQLite database. The sample database contains synthetic customers and orders.
Queries are restricted to read-only `SELECT` statements.

## Setup

Use Python 3.10 or later, install the project dependencies, and configure either
Azure OpenAI or OpenAI credentials in `.env`. Azure OpenAI settings are read
from `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`,
`AZURE_OPENAI_API_VERSION`, and `AZURE_OPENAI_API_KEY`. For OpenAI, set
`OPENAI_API_KEY` and optionally `OPENAI_MODEL`.

```powershell
python -m pip install -r requirements.txt
```

The SQLite file defaults to `data/coforge.db`. Set `SQLITE_DATABASE_PATH` in
`.env` to use a different file.

## Create and run the demo

```powershell
python demo_database.py
python main.py
```

At the prompt, ask a question such as "Which customer has the most orders?"
Enter `exit` or `quit` to leave. To run one question and exit:

```powershell
python main.py --query "Show the total value of orders by customer"
```

The application uses a generator agent followed by a validator agent. The
database tools expose the schema and enforce read-only SQL. To initialize the
demo database through the application, run `python main.py --init-demo`.

## Tests

```powershell
python -m pytest
```