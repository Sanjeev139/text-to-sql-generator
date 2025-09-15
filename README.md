// ...existing code...

# 📝 LanguageQueryGenerator

A secure, interactive Text-to-SQL chatbot powered by LLMs (Ollama) and Streamlit. Users can ask questions in natural language, and the app generates, validates, and executes safe SQL queries on a PostgreSQL database, returning results in a conversational UI.

---

## Features

- **Chatbot UI**: ChatGPT-like interface using Streamlit.
- **LLM Integration**: Uses Ollama (e.g., Mistral) to generate SQL from natural language.
- **Schema Awareness**: Dynamically fetches and formats the database schema for the LLM.
- **SQL Validation**: Prevents unsafe queries (e.g., DROP, DELETE, UPDATE, INSERT, ALTER).
- **Live Execution**: Executes validated queries and displays results in the chat.
- **PostgreSQL Backend**: Connects to a local PostgreSQL database.

---

## Architecture

```mermaid
graph TD
    A[User] -- Chat Input --> B[Streamlit UI]
    B -- User Query --> C[Ollama LLM]
    C -- SQL Query --> D[Validator]
    D -- Valid SQL --> E[DB Utils]
    D -- Invalid SQL --> B
    E -- Query Result --> B
    F[Schema Utils] -- Schema --> C
    G[PostgreSQL DB] -- Data --> E
    E -- Data --> G
```
## File Structure

```
LanguageQueryGenerator/
│
├── app/
│   ├── app.py              # Streamlit UI and chat logic
│   ├── db_utils.py         # DB connection and query execution
│   ├── models_utils.py     # LLM prompt and response handling
│   ├── schema_utils.py     # Schema extraction and formatting
│   └── validator.py        # SQL safety validation
│
├── data/
│   ├── create_table.py     # Script to initialize DB schema/data
│   └── sample_db.sql       # Example SQL for table and data
│
├── requirement.txt         # Python dependencies
└── README.md               # Project documentation
```

---

## Setup & Usage

### 1. Install Requirements

```bash
pip install -r requirement.txt
```

### 2. Set Up PostgreSQL

- Ensure PostgreSQL is running locally with a database named `Personal` and user/password as `admin`.
- Initialize the schema and data:

```bash
cd data
python create_table.py
```

### 3. Start Ollama

Make sure Ollama is installed and running with the desired model (e.g., `mistral`).

### 4. Run the App

```bash
streamlit run app/app.py
```

---

## How It Works

1. **User** enters a natural language question in the chat.
2. **Schema** is fetched from the database and formatted.
3. **LLM** (Ollama) generates an SQL query using the schema and user prompt.
4. **Validator** checks the SQL for safety and schema compliance.
5. If valid, the query is executed and results are shown in the chat.

---

## Security

- Only SELECT queries are allowed.
- Tables must exist in the schema.
- Dangerous SQL commands are blocked.

---

## Requirements

- Python 3.8+
- PostgreSQL
- [Ollama](https://ollama.com/) with a supported model (e.g., Mistral)
- See `requirement.txt` for Python packages.

---

## Customization

- To use a different LLM, update `models_utils.py`.
- To change DB credentials, update `db_utils.py` and `schema_utils.py`.

---

## License

MIT

---
