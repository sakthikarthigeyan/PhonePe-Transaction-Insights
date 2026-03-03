import pandas as pd
from database.db_connection import get_connection


def load_csv_to_mysql(csv_path, table_name):
    conn = get_connection()
    cursor = conn.cursor()

    df = pd.read_csv(csv_path)

    for _, row in df.iterrows():
        placeholders = ', '.join(['%s'] * len(row))
        query = f"INSERT INTO {table_name} VALUES ({placeholders})"
        cursor.execute(query, tuple(row))

    conn.commit()
    cursor.close()
    conn.close()
    print(f"Data loaded into {table_name}")