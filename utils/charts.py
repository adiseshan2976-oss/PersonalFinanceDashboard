import matplotlib.pyplot as plt

from database.database import fetch_all



def get_expense_categories():

    data = fetch_all(
        """
        SELECT category, SUM(amount)
        FROM transactions
        WHERE type='Expense'
        GROUP BY category
        """
    )

    return data



def create_expense_pie_chart():

    data = get_expense_categories()


    if not data:
        return None


    labels = []
    values = []


    for row in data:

        labels.append(row[0])

        values.append(row[1])


    fig, ax = plt.subplots(
        figsize=(4,3)
    )


    ax.pie(
        values,
        labels=labels,
        autopct="%1.1f%%"
    )


    ax.set_title(
        "Expense Breakdown"
    )


    return fig



def create_income_expense_chart():

    income = fetch_all(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Income'
        """
    )[0][0]


    expense = fetch_all(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Expense'
        """
    )[0][0]


    income = income if income else 0

    expense = expense if expense else 0



    fig, ax = plt.subplots(
        figsize=(4,3)
    )


    ax.bar(
        [
            "Income",
            "Expense"
        ],
        [
            income,
            expense
        ]
    )


    ax.set_title(
        "Income vs Expense"
    )


    return fig