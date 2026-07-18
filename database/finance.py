from database.database import (
    execute_query,
    fetch_all,
    fetch_one
)



def create_finance_table():

    execute_query(
        """
        CREATE TABLE IF NOT EXISTS transactions(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            category TEXT,

            description TEXT,

            amount REAL,

            type TEXT,

            date TEXT

        )
        """
    )



def add_transaction(
        user_id,
        category,
        description,
        amount,
        transaction_type,
        date
):

    execute_query(
        """
        INSERT INTO transactions
        (
            user_id,
            category,
            description,
            amount,
            type,
            date
        )

        VALUES (?, ?, ?, ?, ?, ?)

        """,
        (
            user_id,
            category,
            description,
            amount,
            transaction_type,
            date
        )
    )



def get_transactions(user_id):

    return fetch_all(
        """
        SELECT

            description,
            amount,
            type,
            date

        FROM transactions

        WHERE user_id=?

        ORDER BY id DESC

        """,
        (
            user_id,
        )
    )



def get_all_transactions(user_id):

    return fetch_all(
        """
        SELECT

            id,
            category,
            description,
            amount,
            type,
            date

        FROM transactions

        WHERE user_id=?

        ORDER BY id DESC

        """,
        (
            user_id,
        )
    )



def delete_transaction(transaction_id):

    execute_query(
        """
        DELETE FROM transactions

        WHERE id=?

        """,
        (
            transaction_id,
        )
    )



def update_transaction(
        transaction_id,
        category,
        description,
        amount,
        transaction_type
):

    execute_query(
        """
        UPDATE transactions

        SET

            category=?,

            description=?,

            amount=?,

            type=?


        WHERE id=?

        """,
        (
            category,
            description,
            amount,
            transaction_type,
            transaction_id
        )
    )



def get_total_income(user_id):

    result = fetch_one(
        """
        SELECT SUM(amount)

        FROM transactions

        WHERE user_id=?

        AND type='Income'

        """,
        (
            user_id,
        )
    )


    if result and result[0]:

        return result[0]


    return 0



def get_total_expense(user_id):

    result = fetch_one(
        """
        SELECT SUM(amount)

        FROM transactions

        WHERE user_id=?

        AND type='Expense'

        """,
        (
            user_id,
        )
    )


    if result and result[0]:

        return result[0]


    return 0