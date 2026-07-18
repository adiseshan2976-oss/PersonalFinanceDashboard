import tkinter as tk
from tkinter import ttk

from database.finance import (
    get_total_income,
    get_total_expense,
    fetch_all
)

from gui.session import get_user_id


from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg



class Analytics(tk.Frame):

    def __init__(self, parent):

        super().__init__(
            parent,
            bg="#f5f6fa"
        )

        self.create_widgets()



    def create_widgets(self):

        tk.Label(
            self,
            text="📊 Finance Analytics",
            font=("Arial",28,"bold"),
            bg="#f5f6fa"
        ).pack(
            pady=20
        )


        user_id = get_user_id()


        if user_id is None:

            user_id = 1



        income = get_total_income(
            user_id
        )


        expense = get_total_expense(
            user_id
        )



        self.create_cards(
            income,
            expense
        )



        self.create_charts(
            user_id,
            income,
            expense
        )



    def create_cards(
        self,
        income,
        expense
    ):


        frame = tk.Frame(
            self,
            bg="#f5f6fa"
        )

        frame.pack(
            pady=10
        )


        data = [

            ("💰 Income",income),

            ("💸 Expense",expense),

            ("🏦 Balance",income-expense)

        ]


        for title,value in data:


            card=tk.Frame(
                frame,
                width=220,
                height=100,
                bg="white",
                bd=2,
                relief="ridge"
            )


            card.pack(
                side="left",
                padx=15
            )


            card.pack_propagate(False)



            tk.Label(
                card,
                text=title,
                font=("Arial",14,"bold"),
                bg="white"
            ).pack(
                pady=10
            )


            tk.Label(
                card,
                text=f"₹ {value:,.2f}",
                font=("Arial",18,"bold"),
                bg="white"
            ).pack()



    def create_charts(
        self,
        user_id,
        income,
        expense
    ):


        chart_frame=tk.Frame(
            self,
            bg="#f5f6fa"
        )

        chart_frame.pack(
            fill="both",
            expand=True,
            pady=20
        )



        # Income Expense Bar Chart


        fig1=Figure(
            figsize=(4,3),
            dpi=100
        )


        ax1=fig1.add_subplot(111)


        ax1.bar(
            [
                "Income",
                "Expense"
            ],
            [
                income,
                expense
            ]
        )


        ax1.set_title(
            "Income vs Expense"
        )



        canvas1=FigureCanvasTkAgg(
            fig1,
            chart_frame
        )


        canvas1.draw()


        canvas1.get_tk_widget().pack(
            side="left",
            padx=20
        )



        # Expense Pie Chart


        categories=[]

        amounts=[]



        rows=fetch_all(
            """
            SELECT category,SUM(amount)

            FROM transactions

            WHERE user_id=?

            AND type='Expense'

            GROUP BY category

            """,
            (
                user_id,
            )
        )



        for row in rows:

            categories.append(
                row[0]
            )

            amounts.append(
                row[1]
            )



        fig2=Figure(
            figsize=(4,3),
            dpi=100
        )


        ax2=fig2.add_subplot(111)



        if amounts:


            ax2.pie(
                amounts,
                labels=categories,
                autopct="%1.1f%%"
            )


        else:

            ax2.text(
                0.5,
                0.5,
                "No Expense Data",
                ha="center"
            )


        ax2.set_title(
            "Expense Split"
        )



        canvas2=FigureCanvasTkAgg(
            fig2,
            chart_frame
        )


        canvas2.draw()


        canvas2.get_tk_widget().pack(
            side="left",
            padx=20
        )