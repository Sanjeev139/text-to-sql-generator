# app/validator.py
import sqlparse

def validate_sql(query: str, schema_dict: dict) -> bool:
    """
    Validate query against schema and check for unsafe commands.
    """
    forbidden = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER"]
    if any(cmd in query.upper() for cmd in forbidden):
        return False

    parsed = sqlparse.parse(query)
    if not parsed:
        return False

    # Optional: ensure tables exist in schema
    for table in schema_dict.keys():
        if table in query:
            return True

    return False
