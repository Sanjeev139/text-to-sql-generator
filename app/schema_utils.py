# app/schema_utils.py
import psycopg2

def get_schema():
    conn = psycopg2.connect(
        dbname="Personal",
        user="admin",
        password="admin",
        host="localhost",
        port="5432"
    )
    cursor = conn.cursor()

    query = """
    SELECT table_name, column_name, data_type
    FROM information_schema.columns
    WHERE table_schema = 'public'
    ORDER BY table_name;
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()

    schema_dict = {}
    for table, col, dtype in rows:
        schema_dict.setdefault(table, []).append(f"{col} ({dtype})")
    
    return schema_dict

def format_schema(schema_dict):
    schema_str = ""
    for table, cols in schema_dict.items():
        schema_str += f"\nTable: {table}\nColumns: {', '.join(cols)}\n"
    return schema_str
