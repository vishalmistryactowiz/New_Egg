import mysql.connector

def make_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="new_egg"
    )
    return conn

def create_table(table_name: str, rows: list[dict]):
    cols = []
    for col, val in rows[0].items():
        if isinstance(val, int):
            dtype = "INT"
        elif isinstance(val, float):
            dtype = "FLOAT"
        elif isinstance(val, bool):
            dtype = "BOOLEAN"
        else:
            dtype = "VARCHAR(255)"
        cols.append(f"{col} {dtype}")
    columns_query = ",".join(cols)

    q = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        {columns_query}
    )
    """
    conn = make_connection()
    cursor = conn.cursor()
    cursor.execute(q)
    conn.commit()
    cursor.close()
    conn.close()

def insert_into_db(table_name: str, rows: list[dict]):
    cols = ",".join(list(rows[0].keys()))
    vals = ",".join(['%s'] * len(rows[0].keys()))
    q = f"INSERT IGNORE INTO {table_name} ({cols}) VALUES ({vals})"
    conn = make_connection()
    cursor = conn.cursor()
    cursor.executemany(q, [tuple(r.values()) for r in rows])
    conn.commit()