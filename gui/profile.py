import tkinter as tk

from database.finance import (
    get_total_income,
    get_total_expense
)

from gui.session import get_user_id, get_user



class Profile(tk.Frame):

    def __init__(self, parent):

        super().__init__(
            parent,
            bg="#f1f5f9"
        )

        self.create_widgets()



    def create_widgets(self):


        user = get_user()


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



        tk.Label(
            self,
            text="👤 My Profile",
            font=("Arial",30,"bold"),
            bg="#f1f5f9"
        ).pack(
            pady=20
        )



        card = tk.Frame(
            self,
            width=600,
            height=450,
            bg="white",
            bd=2,
            relief="ridge"
        )


        card.pack(
            pady=20
        )


        card.pack_propagate(False)



        # Avatar


        tk.Label(
            card,
            text="👨‍💼",
            font=("Arial",70),
            bg="white"
        ).pack(
            pady=15
        )



        name="Guest"


        email="-"



        if user:

            name=user[1]

            email=user[2]



        tk.Label(
            card,
            text=name,
            font=("Arial",22,"bold"),
            bg="white"
        ).pack()



        tk.Label(
            card,
            text=email,
            font=("Arial",13),
            bg="white",
            fg="#64748b"
        ).pack(
            pady=5
        )



        tk.Label(
            card,
            text="💰 Financial Summary",
            font=("Arial",18,"bold"),
            bg="white"
        ).pack(
            pady=15
        )



        self.stat(
            card,
            "Total Income",
            income
        )


        self.stat(
            card,
            "Total Expense",
            expense
        )


        self.stat(
            card,
            "Balance",
            balance
        )



    def stat(
        self,
        parent,
        title,
        value
    ):


        tk.Label(
            parent,
            text=f"{title} : ₹ {value:,.2f}",
            font=("Arial",14),
            bg="white"
        ).pack(
            pady=5
        )