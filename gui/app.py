import tkinter as tk

from gui.sidebar import Sidebar

from gui.dashboard import Dashboard
from gui.transactions import Transactions
from gui.transaction_list import TransactionList
from gui.budgets import Budgets
from gui.savings import Savings
from gui.analytics import Analytics
from gui.settings import Settings
from gui.ai_assistant import AIAssistant
from gui.profile import Profile
from gui.notifications import Notifications



class FinanceApp(tk.Tk):


    def __init__(self):

        super().__init__()


        self.title(
            "Smart Finance Dashboard"
        )


        self.geometry(
            "1200x750"
        )


        self.configure(
            bg="#f1f5f9"
        )



        self.container = tk.Frame(
            self,
            bg="#f1f5f9"
        )


        self.container.pack(
            fill="both",
            expand=True
        )



        self.content = tk.Frame(
            self.container,
            bg="#f1f5f9"
        )


        self.content.pack(
            side="right",
            fill="both",
            expand=True
        )



        self.sidebar = Sidebar(

            self.container,

            self.show_dashboard,

            self.show_transactions,

            self.show_transaction_list,

            self.show_budgets,

            self.show_savings,

            self.show_analytics,

            self.show_settings,

            self.show_ai,

            self.show_profile,

            self.show_notifications,

            self.logout

        )


        self.sidebar.pack(
            side="left",
            fill="y"
        )



        self.show_dashboard()



    def clear_content(self):

        for widget in self.content.winfo_children():

            widget.destroy()



    def load_page(
        self,
        page,
        *args
    ):

        self.clear_content()


        screen = page(
            self.content,
            *args
        )


        screen.pack(
            fill="both",
            expand=True
        )



    def show_dashboard(self):

        self.load_page(
            Dashboard
        )



    def show_transactions(self):

        self.load_page(
            Transactions
        )



    def show_transaction_list(self):

        self.load_page(
            TransactionList
        )



    def show_budgets(self):

        self.load_page(
            Budgets
        )



    def show_savings(self):

        self.load_page(
            Savings
        )



    def show_analytics(self):

        self.load_page(
            Analytics
        )



    def show_settings(self):

        self.load_page(
            Settings
        )



    def show_ai(self):

        self.load_page(
            AIAssistant
        )



    def show_profile(self):

        self.load_page(
            Profile
        )



    def show_notifications(self):

        messages = [

            "👋 Welcome back to Smart Finance",

            "💰 Keep tracking your expenses",

            "🎯 Continue working towards savings goals",

            "📊 Review your monthly analytics"

        ]


        self.load_page(
            Notifications,
            messages
        )



    def logout(self):

        self.destroy()