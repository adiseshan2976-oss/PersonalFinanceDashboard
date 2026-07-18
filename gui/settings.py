import tkinter as tk
from tkinter import ttk, messagebox

from config import theme

from gui.session import get_user



class Settings(tk.Frame):

    def __init__(self, parent):

        self.colors = self.get_colors()

        super().__init__(
            parent,
            bg=self.colors["BACKGROUND"]
        )


        self.create_widgets()



    def get_colors(self):

        if hasattr(theme, "get_theme"):

            return theme.get_theme()


        return {

            "BACKGROUND": "#f1f5f9",
            "CARD": "white",
            "TEXT": "#1e293b",
            "PRIMARY": "#2563eb",
            "SUCCESS": "#16a34a",
            "DANGER": "#dc2626",
            "SIDEBAR": "#1e293b"

        }



    def create_widgets(self):

        c = self.colors


        tk.Label(
            self,
            text="⚙ Settings",
            font=("Arial",28,"bold"),
            fg=c["TEXT"],
            bg=c["BACKGROUND"]
        ).pack(
            pady=25
        )



        card = tk.Frame(
            self,
            bg=c["CARD"],
            bd=2,
            relief="ridge"
        )


        card.pack(
            padx=80,
            pady=20,
            fill="x"
        )



        tk.Label(
            card,
            text="👤 Account",
            font=("Arial",18,"bold"),
            bg=c["CARD"],
            fg=c["TEXT"]
        ).pack(
            anchor="w",
            padx=20,
            pady=10
        )



        user = get_user()


        if user:

            name = user[1]

            email = user[2]

        else:

            name = "Guest"

            email = "-"



        tk.Label(
            card,
            text=f"Name : {name}",
            bg=c["CARD"],
            fg=c["TEXT"],
            font=("Arial",13)
        ).pack(
            anchor="w",
            padx=30,
            pady=5
        )



        tk.Label(
            card,
            text=f"Email : {email}",
            bg=c["CARD"],
            fg=c["TEXT"],
            font=("Arial",13)
        ).pack(
            anchor="w",
            padx=30
        )



        pref = tk.Frame(
            self,
            bg=c["CARD"],
            bd=2,
            relief="ridge"
        )


        pref.pack(
            padx=80,
            pady=20,
            fill="x"
        )



        tk.Label(
            pref,
            text="🎨 Preferences",
            font=("Arial",18,"bold"),
            bg=c["CARD"],
            fg=c["TEXT"]
        ).pack(
            anchor="w",
            padx=20,
            pady=10
        )



        self.currency = ttk.Combobox(
            pref,
            values=[
                "₹ INR",
                "$ USD",
                "€ EURO"
            ],
            width=15
        )


        self.currency.current(0)


        self.currency.pack(
            pady=10
        )



        tk.Button(
            pref,
            text="🌙 Toggle Theme",
            bg=c["SIDEBAR"],
            fg="white",
            command=self.toggle_theme
        ).pack(
            pady=15
        )



        tk.Button(
            self,
            text="💾 Save Settings",
            bg=c["SUCCESS"],
            fg="white",
            font=("Arial",13),
            command=self.save
        ).pack(
            pady=20
        )



    def toggle_theme(self):

        if hasattr(theme,"toggle_theme"):

            theme.toggle_theme()


        messagebox.showinfo(
            "Theme",
            "Theme changed. Restart application."
        )



    def save(self):

        messagebox.showinfo(
            "Saved",
            "Settings saved successfully"
        )