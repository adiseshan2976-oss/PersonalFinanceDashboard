import sqlite3
import os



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



def create_budget_table():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS budgets(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            category TEXT,

            amount REAL,

            month TEXT

        )
        """
    )


    conn.commit()

    conn.close()



def add_budget(
    user_id,
    category,
    amount,
    month
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO budgets
        (
            user_id,
            category,
            amount,
            month
        )

        VALUES(?,?,?,?)

        """,
        (
            user_id,
            category,
            amount,
            month
        )
    )


    conn.commit()

    conn.close()



def get_budgets(
    user_id
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT

        id,
        category,
        amount,
        month

        FROM budgets

        WHERE user_id=?

        ORDER BY id DESC

        """,
        (
            user_id,
        )
    )


    data = cursor.fetchall()


    conn.close()


    return data



def delete_budget(
    budget_id
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        DELETE FROM budgets

        WHERE id=?

        """,
        (
            budget_id,
        )
    )


    conn.commit()

    conn.close()



def get_category_expense(
    user_id,
    category
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT SUM(amount)

        FROM transactions

        WHERE user_id=?

        AND category=?

        AND type='Expense'

        """,
        (
            user_id,
            category
        )
    )


    result = cursor.fetchone()


    conn.close()


    if result and result[0]:

        return result[0]


    return 0



def get_budget_status(
    user_id
):

    budgets = get_budgets(
        user_id
    )


    result = []


    for budget in budgets:

        budget_id = budget[0]

        category = budget[1]

        limit_amount = budget[2]

        month = budget[3]


        spent = get_category_expense(
            user_id,
            category
        )


        remaining = limit_amount - spent


        status = "OK"


        if remaining < 0:

            status = "OVER BUDGET"



        result.append(
            (
                budget_id,
                category,
                limit_amount,
                spent,
                remaining,
                status
            )
        )


    return result