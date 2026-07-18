import tkinter as tk

from database.users import create_users_table
from database.finance import create_finance_table
from database.budget import create_budget_table
from database.savings import create_savings_table

from gui.login import Login
from gui.register import Register
from gui.app import FinanceApp
from gui.splash import Splash



# Create database tables

create_users_table()
create_finance_table()
create_budget_table()
create_savings_table()



class SmartFinance:


    def __init__(self):

        self.root = tk.Tk()


        self.root.title(
            "Smart Finance"
        )


        self.root.geometry(
            "500x450"
        )


        self.root.configure(
            bg="#f5f6fa"
        )


        # keep splash reference

        self.splash = Splash(
            self.root,
            self.show_login
        )



    def clear(self):

        for widget in self.root.winfo_children():

            widget.destroy()



    def show_login(self):

        self.clear()


        self.root.geometry(
            "500x450"
        )


        Login(
            self.root,
            self.open_dashboard,
            self.show_register
        ).pack(
            fill="both",
            expand=True
        )



    def show_register(self):

        self.clear()


        Register(
            self.root,
            self.show_login
        ).pack(
            fill="both",
            expand=True
        )



    def open_dashboard(self):

        self.root.destroy()


        app = FinanceApp()


        app.mainloop()



if __name__ == "__main__":

    app = SmartFinance()

    app.root.mainloop()