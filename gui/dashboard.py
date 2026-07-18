import tkinter as tk
from tkinter import ttk, messagebox
import threading

from database.finance import (
    get_total_income,
    get_total_expense,
    fetch_all
)

from gui.session import get_user_id

from services.voice_ai import (
    continuous_voice_assistant
)

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class Dashboard(tk.Frame):

    def __init__(self, parent):

        super().__init__(
            parent,
            bg="#f1f5f9"
        )

        self.ai_response = None

        self.create_widgets()


    def create_widgets(self):

        try:

            user_id = get_user_id()

            print(
                "DASHBOARD USER ID:",
                user_id
            )


            if user_id is None:
                user_id = 1


            income = get_total_income(user_id)

            expense = get_total_expense(user_id)

            balance = income - expense



            tk.Label(
                self,
                text="🏠 Smart Finance Dashboard",
                font=("Arial",28,"bold"),
                bg="#f1f5f9"
            ).pack(pady=20)



            # SUMMARY

            card_frame = tk.Frame(
                self,
                bg="#f1f5f9"
            )

            card_frame.pack()


            self.create_card(
                card_frame,
                "💰 Income",
                income
            )

            self.create_card(
                card_frame,
                "💸 Expense",
                expense
            )

            self.create_card(
                card_frame,
                "🏦 Balance",
                balance
            )



            # AI BUTTON

            tk.Button(
                self,
                text="🎤 Ask Finance AI",
                font=("Arial",14,"bold"),
                command=self.start_ai_voice
            ).pack(pady=15)


            self.ai_response = tk.Label(
                self,
                text="AI Ready",
                font=("Arial",12),
                bg="#f1f5f9"
            )

            self.ai_response.pack()



            self.create_transactions(
                user_id
            )


        except Exception as e:

            print(
                "DASHBOARD ERROR:",
                e
            )

            messagebox.showerror(
                "Dashboard Error",
                str(e)
            )



    def create_card(
        self,
        parent,
        title,
        amount
    ):


        box = tk.Frame(
            parent,
            width=220,
            height=120,
            bg="white",
            relief="ridge",
            bd=2
        )

        box.pack(
            side="left",
            padx=15
        )


        box.pack_propagate(False)


        tk.Label(
            box,
            text=title,
            font=("Arial",15,"bold"),
            bg="white"
        ).pack(
            pady=15
        )


        tk.Label(
            box,
            text=f"₹ {amount:,.2f}",
            font=("Arial",20,"bold"),
            bg="white"
        ).pack()



    def create_transactions(
        self,
        user_id
    ):


        tk.Label(
            self,
            text="📜 Recent Transactions",
            font=("Arial",20,"bold"),
            bg="#f1f5f9"
        ).pack(
            pady=20
        )


        table = ttk.Treeview(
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

            table.heading(
                col,
                text=col.title()
            )

            table.column(
                col,
                width=120
            )


        try:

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

                LIMIT 10
                """,
                (user_id,)
            )


            for row in rows:

                table.insert(
                    "",
                    "end",
                    values=row
                )


        except Exception as e:

            print(
                "TRANSACTION ERROR:",
                e
            )


        table.pack(
            padx=30,
            pady=10
        )



    def start_ai_voice(self):

        user_id = get_user_id()

        if user_id is None:
            user_id = 1


        self.ai_response.config(
            text="🎙 Listening..."
        )


        def run():

            answer = continuous_voice_assistant(
                user_id
            )


            self.after(
                0,
                lambda:
                self.ai_response.config(
                    text=f"🤖 {answer}"
                )
            )


        threading.Thread(
            target=run,
            daemon=True
        ).start()



    def refresh_dashboard(self):

        for widget in self.winfo_children():

            widget.destroy()


        self.create_widgets()