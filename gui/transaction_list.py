import tkinter as tk
from tkinter import ttk, filedialog, messagebox

import csv

from database.finance import fetch_all
from database.finance import get_total_income, get_total_expense

from gui.session import get_user_id

from utils.report import create_pdf_report



class TransactionList(tk.Frame):

    def __init__(self, parent):

        super().__init__(
            parent,
            bg="#f1f5f9"
        )


        self.search_text = tk.StringVar()

        self.filter_type = tk.StringVar(
            value="All"
        )


        self.create_widgets()



    def create_widgets(self):


        tk.Label(
            self,
            text="📜 Transaction History",
            font=("Arial",30,"bold"),
            bg="#f1f5f9"
        ).pack(
            pady=20
        )



        controls = tk.Frame(
            self,
            bg="#f1f5f9"
        )

        controls.pack(
            pady=10
        )



        tk.Entry(
            controls,
            textvariable=self.search_text,
            width=25,
            font=("Arial",12)
        ).pack(
            side="left",
            padx=5
        )



        ttk.Combobox(
            controls,
            textvariable=self.filter_type,
            values=[
                "All",
                "Income",
                "Expense"
            ],
            state="readonly",
            width=12
        ).pack(
            side="left",
            padx=5
        )



        tk.Button(
            controls,
            text="🔎 Search",
            command=self.load_transactions
        ).pack(
            side="left",
            padx=5
        )



        tk.Button(
            controls,
            text="🔄 Refresh",
            command=self.load_transactions
        ).pack(
            side="left",
            padx=5
        )



        tk.Button(
            controls,
            text="📄 Export CSV",
            command=self.export_csv
        ).pack(
            side="left",
            padx=5
        )



        tk.Button(
            controls,
            text="📘 PDF Report",
            command=self.export_pdf
        ).pack(
            side="left",
            padx=5
        )



        self.table = ttk.Treeview(

            self,

            columns=(

                "date",
                "category",
                "type",
                "amount"

            ),

            show="headings"

        )



        for col in (

            "date",
            "category",
            "type",
            "amount"

        ):

            self.table.heading(
                col,
                text=col.title()
            )



        self.table.pack(
            padx=40,
            pady=20,
            fill="both",
            expand=True
        )


        self.load_transactions()



    def load_transactions(self):


        for item in self.table.get_children():

            self.table.delete(item)



        user_id = get_user_id()


        if user_id is None:

            user_id = 1



        search = self.search_text.get()

        selected = self.filter_type.get()



        query = """

        SELECT

        date,
        category,
        type,
        amount

        FROM transactions

        WHERE user_id=?

        """



        params = [
            user_id
        ]



        if search:


            query += """

            AND category LIKE ?

            """


            params.append(
                "%" + search + "%"
            )



        if selected != "All":


            query += """

            AND type=?

            """


            params.append(
                selected
            )



        query += """

        ORDER BY id DESC

        """



        rows = fetch_all(
            query,
            tuple(params)
        )



        for row in rows:

            self.table.insert(
                "",
                "end",
                values=row
            )



    def export_csv(self):


        user_id = get_user_id()


        if user_id is None:

            user_id = 1



        rows = fetch_all(

            """

            SELECT

            date,
            category,
            type,
            amount

            FROM transactions

            WHERE user_id=?

            ORDER BY id DESC

            """,

            (user_id,)

        )



        filename = filedialog.asksaveasfilename(

            defaultextension=".csv",

            filetypes=[

                (
                    "CSV Files",
                    "*.csv"
                )

            ]

        )



        if filename:


            with open(
                filename,
                "w",
                newline=""
            ) as file:


                writer = csv.writer(
                    file
                )


                writer.writerow(

                    [
                        "Date",
                        "Category",
                        "Type",
                        "Amount"
                    ]

                )


                writer.writerows(
                    rows
                )



            messagebox.showinfo(
                "Success",
                "CSV exported successfully"
            )



    def export_pdf(self):


        user_id = get_user_id()


        if user_id is None:

            user_id = 1



        income = get_total_income(
            user_id
        )


        expense = get_total_expense(
            user_id
        )


        balance = income - expense



        transactions = fetch_all(

            """

            SELECT

            date,
            category,
            type,
            amount

            FROM transactions

            WHERE user_id=?

            ORDER BY id DESC

            LIMIT 20

            """,

            (user_id,)

        )



        filename = filedialog.asksaveasfilename(

            defaultextension=".pdf",

            filetypes=[

                (
                    "PDF Files",
                    "*.pdf"
                )

            ]

        )



        if filename:


            create_pdf_report(

                filename,

                income,

                expense,

                balance,

                transactions

            )


            messagebox.showinfo(

                "Success",

                "PDF report created"

            )