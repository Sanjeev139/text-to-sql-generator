import psycopg2

def init_db():
    conn = psycopg2.connect(
        dbname="Personal",
        user="admin",
        password="admin",
        host="localhost",
        port="5432"
    )
    cursor = conn.cursor()
    
    with open("sample_db.sql", "r") as f:
        sql = f.read()
        cursor.execute(sql)
    
    conn.commit()
    conn.close()
    print("✅ Database initialized!")

init_db()
