import sqlite3
import os


# Main database location
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATABASE = os.path.join(
    BASE_DIR,
    "database",
    "finance.db"
)



def get_connection():

    return sqlite3.connect(
        DATABASE
    )



def execute_query(
    query,
    params=()
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        query,
        params
    )

    conn.commit()

    conn.close()



def fetch_all(
    query,
    params=()
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        query,
        params
    )

    data = cursor.fetchall()

    conn.close()

    return data



def fetch_one(
    query,
    params=()
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        query,
        params
    )

    data = cursor.fetchone()

    conn.close()

    return data