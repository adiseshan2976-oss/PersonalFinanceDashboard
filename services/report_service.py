from database.database import fetch_all, fetch_one
from openpyxl import Workbook



def get_report_data():

    income = fetch_one(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Income'
        """
    )[0]


    expense = fetch_one(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Expense'
        """
    )[0]


    income = income if income else 0
    expense = expense if expense else 0


    return {
        "income": income,
        "expense": expense,
        "balance": income - expense
    }



def get_transactions():

    return fetch_all(
        """
        SELECT *
        FROM transactions
        ORDER BY id DESC
        """
    )



def export_excel():

    workbook = Workbook()

    sheet = workbook.active

    sheet.title = "Transactions"


    sheet.append(
        [
            "ID",
            "Date",
            "Type",
            "Category",
            "Amount",
            "Description"
        ]
    )


    data = get_transactions()


    for row in data:

        sheet.append(row)


    workbook.save(
        "finance_transactions.xlsx"
    )