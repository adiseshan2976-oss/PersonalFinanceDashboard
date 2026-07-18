from database.database import (
    execute_query,
    fetch_all,
    fetch_one
)


def add_budget(category, amount, month):

    execute_query(
        """
        INSERT INTO budgets
        (category, amount, month)

        VALUES (?, ?, ?)
        """,
        (
            category,
            amount,
            month
        )
    )



def get_budgets():

    return fetch_all(
        """
        SELECT *
        FROM budgets
        ORDER BY id DESC
        """
    )



def delete_budget(budget_id):

    execute_query(
        """
        DELETE FROM budgets
        WHERE id=?
        """,
        (budget_id,)
    )



def get_category_expense(category):

    result = fetch_one(
        """
        SELECT SUM(amount)
        FROM transactions

        WHERE type='Expense'
        AND category=?
        """,
        (category,)
    )


    return result[0] if result[0] else 0