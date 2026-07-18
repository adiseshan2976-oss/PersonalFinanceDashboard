import tkinter as tk

from config import theme
from gui.session import get_user



class Sidebar(tk.Frame):

    def __init__(
        self,
        parent,
        dashboard,
        transactions,
        transaction_list,
        budgets,
        savings,
        analytics,
        settings,
        ai,
        profile,
        notifications,
        logout
    ):


        self.colors = theme.get_theme()


        super().__init__(
            parent,
            bg=self.colors["SIDEBAR"],
            width=240
        )


        self.pack_propagate(False)



        self.buttons = [

            ("🏠 Dashboard", dashboard),
            ("➕ Transactions", transactions),
            ("📜 History", transaction_list),
            ("💰 Budgets", budgets),
            ("🎯 Savings", savings),
            ("📊 Analytics", analytics),
            ("🤖 AI Assistant", ai),
            ("👤 Profile", profile),
            ("🔔 Notifications", notifications),
            ("⚙ Settings", settings)

        ]


        self.logout = logout


        self.create_widgets()



    def create_widgets(self):


        user = get_user()


        username = "User"


        if user:

            username = user[1]



        tk.Label(
            self,
            text="💰",
            font=("Arial",45),
            bg=self.colors["SIDEBAR"],
            fg="white"
        ).pack(
            pady=20
        )



        tk.Label(
            self,
            text="Smart Finance",
            font=("Arial",16,"bold"),
            bg=self.colors["SIDEBAR"],
            fg="white"
        ).pack()



        tk.Label(
            self,
            text=username,
            font=("Arial",12),
            bg=self.colors["SIDEBAR"],
            fg="#cbd5e1"
        ).pack(
            pady=10
        )



        for text,command in self.buttons:


            tk.Button(

                self,

                text=text,

                command=command,

                anchor="w",

                width=22,

                font=("Arial",12),

                bg=self.colors["SIDEBAR"],

                fg="white",

                relief="flat"

            ).pack(

                pady=4

            )



        tk.Frame(
            self,
            bg=self.colors["SIDEBAR"]
        ).pack(
            expand=True
        )



        tk.Button(

            self,

            text="🚪 Logout",

            command=self.logout,

            width=22,

            font=("Arial",12),

            bg=self.colors["DANGER"],

            fg="white"

        ).pack(

            pady=20

        )