import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from database.finance import add_transaction

from gui.session import get_user_id



class Transactions(tk.Frame):

    def __init__(self, parent, back=None):

        super().__init__(
            parent,
            bg="#f1f5f9"
        )

        self.back = back

        self.create_widgets()



    def create_widgets(self):

        tk.Label(
            self,
            text="➕ Add Transaction",
            font=("Arial",26,"bold"),
            bg="#f1f5f9"
        ).pack(
            pady=25
        )



        card = tk.Frame(
            self,
            bg="white",
            bd=2,
            relief="groove"
        )

        card.pack(
            padx=80,
            pady=20,
            ipadx=30,
            ipady=20
        )



        # Category

        tk.Label(
            card,
            text="Category",
            font=("Arial",12),
            bg="white"
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=15
        )


        self.category = ttk.Combobox(
            card,
            values=[
                "Food",
                "Travel",
                "Shopping",
                "Bills",
                "Salary",
                "Entertainment",
                "Other"
            ],
            width=25
        )

        self.category.grid(
            row=0,
            column=1
        )



        # Description

        tk.Label(
            card,
            text="Description",
            font=("Arial",12),
            bg="white"
        ).grid(
            row=1,
            column=0,
            padx=15,
            pady=15
        )


        self.description = tk.Entry(
            card,
            width=28
        )

        self.description.grid(
            row=1,
            column=1
        )



        # Amount

        tk.Label(
            card,
            text="Amount",
            font=("Arial",12),
            bg="white"
        ).grid(
            row=2,
            column=0,
            padx=15,
            pady=15
        )


        self.amount = tk.Entry(
            card,
            width=28
        )

        self.amount.grid(
            row=2,
            column=1
        )



        # Type

        tk.Label(
            card,
            text="Type",
            font=("Arial",12),
            bg="white"
        ).grid(
            row=3,
            column=0,
            padx=15,
            pady=15
        )


        self.transaction_type = tk.StringVar()

        self.transaction_type.set(
            "Expense"
        )


        ttk.Combobox(
            card,
            textvariable=self.transaction_type,
            values=[
                "Income",
                "Expense"
            ],
            width=25
        ).grid(
            row=3,
            column=1
        )



        # Date

        tk.Label(
            card,
            text="Date",
            font=("Arial",12),
            bg="white"
        ).grid(
            row=4,
            column=0,
            padx=15,
            pady=15
        )


        self.date = tk.Entry(
            card,
            width=28
        )

        self.date.insert(
            0,
            datetime.now().strftime(
                "%Y-%m-%d"
            )
        )

        self.date.grid(
            row=4,
            column=1
        )



        tk.Button(
            self,
            text="Save Transaction",
            font=("Arial",14,"bold"),
            bg="#2563eb",
            fg="white",
            padx=30,
            pady=8,
            command=self.save_transaction
        ).pack(
            pady=20
        )



    def save_transaction(self):

        user_id = get_user_id()


        if user_id is None:

            messagebox.showerror(
                "Error",
                "Please login first"
            )

            return



        try:

            add_transaction(

                user_id,

                self.category.get(),

                self.description.get(),

                float(
                    self.amount.get()
                ),

                self.transaction_type.get(),

                self.date.get()

            )


            messagebox.showinfo(
                "Success",
                "Transaction Added"
            )


            self.category.set("")

            self.description.delete(
                0,
                tk.END
            )

            self.amount.delete(
                0,
                tk.END
            )


        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )