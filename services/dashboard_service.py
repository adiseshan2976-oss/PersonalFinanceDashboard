from database.database import fetch_one, fetch_all


def get_total_income():

    result = fetch_one(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Income'
        """
    )

    return result[0] if result and result[0] else 0


def get_total_expense():

    result = fetch_one(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Expense'
        """
    )

    return result[0] if result and result[0] else 0


def get_total_balance():

    return get_total_income() - get_total_expense()


def get_total_transactions():

    result = fetch_one(
        """
        SELECT COUNT(*)
        FROM transactions
        """
    )

    return result[0] if result else 0


def get_recent_transactions(limit=5):

    return fetch_all(
        """
        SELECT date,
               category,
               type,
               amount

        FROM transactions

        ORDER BY id DESC

        LIMIT ?
        """,
        (limit,)
    )