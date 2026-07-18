import tkinter as tk
from tkinter import ttk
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


    def __init__(
        self,
        parent
    ):

        super().__init__(
            parent,
            bg="#f1f5f9"
        )


        self.ai_response = None


        self.create_widgets()



    def create_widgets(
        self
    ):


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



        # TITLE

        tk.Label(
            self,
            text="🏠 Dashboard",
            font=(
                "Arial",
                30,
                "bold"
            ),
            bg="#f1f5f9"
        ).pack(
            pady=20
        )



        # =====================
        # VOICE AI
        # =====================


        voice_frame = tk.Frame(
            self,
            bg="#f1f5f9"
        )


        voice_frame.pack(
            pady=10
        )



        tk.Button(
            voice_frame,
            text="🎤 Ask Finance AI",
            font=(
                "Arial",
                16,
                "bold"
            ),
            bg="#2563eb",
            fg="white",
            width=25,
            command=self.start_ai_voice
        ).pack(
            pady=5
        )



        self.ai_response = tk.Label(
            voice_frame,
            text="AI: Ready",
            font=(
                "Arial",
                13
            ),
            bg="#f1f5f9",
            wraplength=600
        )


        self.ai_response.pack(
            pady=5
        )



        # =====================
        # SUMMARY CARDS
        # =====================


        cards = tk.Frame(
            self,
            bg="#f1f5f9"
        )


        cards.pack(
            pady=10
        )



        self.create_card(
            cards,
            "💰 Income",
            income
        )


        self.create_card(
            cards,
            "💸 Expense",
            expense
        )


        self.create_card(
            cards,
            "🏦 Balance",
            balance
        )



        # KEEP ALL FEATURES

        self.create_progress_cards(
            user_id
        )


        self.create_charts(
            user_id,
            income,
            expense
        )


        self.create_recent_transactions(
            user_id
        )



    # =====================
    # VOICE FUNCTION
    # =====================


    def start_ai_voice(
        self
    ):


        user_id = get_user_id()


        if user_id is None:
            user_id = 1



        self.ai_response.config(
            text="🎙️ Listening..."
        )



        def run_voice():


            answer = continuous_voice_assistant(
    user_id
)


            self.after(
                0,
                lambda:
                self.ai_response.config(
                    text=f"🤖 AI: {answer}"
                )
            )



        threading.Thread(
            target=run_voice,
            daemon=True
        ).start()

    # =====================
    # SUMMARY CARD
    # =====================


    def create_card(
        self,
        parent,
        title,
        amount
    ):


        card = tk.Frame(
            parent,
            width=230,
            height=120,
            bg="white",
            bd=2,
            relief="ridge"
        )


        card.pack(
            side="left",
            padx=15
        )


        card.pack_propagate(
            False
        )


        tk.Label(
            card,
            text=title,
            font=(
                "Arial",
                15,
                "bold"
            ),
            bg="white"
        ).pack(
            pady=15
        )


        tk.Label(
            card,
            text=f"₹ {amount:,.2f}",
            font=(
                "Arial",
                20,
                "bold"
            ),
            bg="white"
        ).pack()





    # =====================
    # BUDGET + SAVINGS
    # =====================


    def create_progress_cards(
        self,
        user_id
    ):


        frame = tk.Frame(
            self,
            bg="#f1f5f9"
        )


        frame.pack(
            pady=20
        )



        # ---------
        # Budget
        # ---------


        budget_card = tk.Frame(
            frame,
            width=350,
            height=130,
            bg="white",
            bd=2,
            relief="ridge"
        )


        budget_card.pack(
            side="left",
            padx=20
        )


        budget_card.pack_propagate(
            False
        )


        tk.Label(
            budget_card,
            text="💰 Budget Status",
            font=(
                "Arial",
                16,
                "bold"
            ),
            bg="white"
        ).pack(
            pady=10
        )


        try:

            result = fetch_all(
                """
                SELECT SUM(amount)
                FROM budgets
                WHERE user_id=?
                """,
                (user_id,)
            )


            budget = result[0][0] or 0


            expense = get_total_expense(
                user_id
            )


            remaining = budget - expense



            if remaining < 0:

                status = (
                    "⚠ Over Budget\n"
                    f"₹ {abs(remaining):,.2f}"
                )

            else:

                status = (
                    "Remaining\n"
                    f"₹ {remaining:,.2f}"
                )


        except Exception:

            status = "No Budget"



        tk.Label(
            budget_card,
            text=status,
            font=(
                "Arial",
                13
            ),
            bg="white"
        ).pack()



        # ---------
        # Savings
        # ---------


        saving_card = tk.Frame(
            frame,
            width=350,
            height=130,
            bg="white",
            bd=2,
            relief="ridge"
        )


        saving_card.pack(
            side="left",
            padx=20
        )


        saving_card.pack_propagate(
            False
        )


        tk.Label(
            saving_card,
            text="🎯 Savings Goals",
            font=(
                "Arial",
                16,
                "bold"
            ),
            bg="white"
        ).pack(
            pady=10
        )


        try:

            result = fetch_all(
                """
                SELECT
                    SUM(saved),
                    SUM(target)

                FROM savings_goals

                WHERE user_id=?
                """,
                (user_id,)
            )[0]



            saved = result[0] or 0

            target = result[1] or 0



            if target:

                progress = (
                    saved / target
                ) * 100


                text = (
                    f"{progress:.1f}% Completed"
                )


            else:

                text = "No Goals"



        except Exception:

            text = "No Goals"



        tk.Label(
            saving_card,
            text=text,
            font=(
                "Arial",
                13
            ),
            bg="white"
        ).pack()

    # =====================
    # CHARTS
    # =====================


    def create_charts(
        self,
        user_id,
        income,
        expense
    ):


        frame = tk.Frame(
            self,
            bg="#f1f5f9"
        )


        frame.pack(
            pady=20
        )



        # ---------------------
        # Income vs Expense
        # ---------------------


        fig1 = Figure(
            figsize=(4,3),
            dpi=100
        )


        ax1 = fig1.add_subplot(111)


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


        canvas1 = FigureCanvasTkAgg(
            fig1,
            frame
        )


        canvas1.draw()


        canvas1.get_tk_widget().pack(
            side="left",
            padx=20
        )



        # ---------------------
        # Expense Split
        # ---------------------


        rows = fetch_all(
            """
            SELECT
                category,
                SUM(amount)

            FROM transactions

            WHERE user_id=?

            AND type='Expense'

            GROUP BY category

            """,
            (user_id,)
        )



        labels = []

        values = []



        for row in rows:

            labels.append(
                row[0]
            )

            values.append(
                row[1]
            )



        fig2 = Figure(
            figsize=(4,3),
            dpi=100
        )


        ax2 = fig2.add_subplot(111)



        if values:


            ax2.pie(
                values,
                labels=labels,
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



        canvas2 = FigureCanvasTkAgg(
            fig2,
            frame
        )


        canvas2.draw()


        canvas2.get_tk_widget().pack(
            side="left",
            padx=20
        )

    # =====================
    # RECENT TRANSACTIONS
    # =====================


    def create_recent_transactions(
        self,
        user_id
    ):


        tk.Label(
            self,
            text="📜 Recent Transactions",
            font=(
                "Arial",
                20,
                "bold"
            ),
            bg="#f1f5f9"
        ).pack(
            pady=15
        )



        table = ttk.Treeview(
            self,
            columns=(
                "date",
                "category",
                "type",
                "amount"
            ),
            show="headings",
            height=7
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


        except Exception:


            pass



        table.pack(
            padx=40,
            pady=10,
            fill="both",
            expand=True
        )





    # =====================
    # REFRESH DASHBOARD
    # =====================


    def refresh_dashboard(
        self
    ):


        for widget in self.winfo_children():

            widget.destroy()



        self.create_widgets()