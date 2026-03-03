import pandas as pd
from database.db_connection import get_connection


def top_states():
    conn = get_connection()
    query = """
    SELECT state, SUM(transaction_amount) AS total_amount
    FROM aggregated_transaction
    GROUP BY state
    ORDER BY total_amount DESC
    LIMIT 10
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df


def transaction_categories():
    conn = get_connection()
    query = """
    SELECT transaction_type, SUM(transaction_amount) AS total_amount
    FROM aggregated_transaction
    GROUP BY transaction_type
    ORDER BY total_amount DESC
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df


def yearly_trend():
    conn = get_connection()
    query = """
    SELECT year, SUM(transaction_amount) AS total_amount
    FROM aggregated_transaction
    GROUP BY year
    ORDER BY year
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df