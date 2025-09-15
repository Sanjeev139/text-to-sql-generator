# app/model_utils.py
import subprocess

def query_ollama(prompt: str, schema: str, model: str = "mistral"):
    full_prompt = f"""
    You are an expert SQL assistant.
    Use the following schema to generate queries:
    {schema}

    Rules:
    - Only use tables/columns from the schema.
    - Do not use DROP, DELETE, UPDATE, or INSERT.
    - Return ONLY the SQL query without explanation.

    User request:
    {prompt}
    """

    result = subprocess.run(
        ["ollama", "run", model],
        input=full_prompt.encode("utf-8"),
        capture_output=True
    )

    return result.stdout.decode("utf-8").strip()
