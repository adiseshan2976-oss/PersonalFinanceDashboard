from database.database import execute_query


def create_tables():

    transactions = """

    CREATE TABLE IF NOT EXISTS transactions (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        date TEXT NOT NULL,

        type TEXT NOT NULL,

        category TEXT NOT NULL,

        amount REAL NOT NULL,

        description TEXT

    )

    """


    budgets = """

    CREATE TABLE IF NOT EXISTS budgets (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        category TEXT NOT NULL,

        amount REAL NOT NULL,

        month TEXT NOT NULL

    )

    """


    savings = """

    CREATE TABLE IF NOT EXISTS savings (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        goal TEXT NOT NULL,

        target REAL NOT NULL,

        saved REAL DEFAULT 0

    )

    """


    execute_query(transactions)

    execute_query(budgets)

    execute_query(savings)