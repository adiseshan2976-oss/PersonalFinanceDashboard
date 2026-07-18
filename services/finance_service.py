from database.database import fetch_all


def get_total_income():

    result = fetch_all(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Income'
        """
    )

    return result[0][0] or 0



def get_total_expenses():

    result = fetch_all(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Expense'
        """
    )

    return result[0][0] or 0



def get_balance():

    income = get_total_income()

    expense = get_total_expenses()

    return income - expense



def get_recent_transactions(limit=5):

    return fetch_all(
        """
        SELECT *
        FROM transactions
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    )