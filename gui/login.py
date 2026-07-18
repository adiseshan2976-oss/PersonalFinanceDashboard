import tkinter as tk
from tkinter import messagebox

from database.users import get_user

from gui.session import set_user



class Login(tk.Frame):

    def __init__(
        self,
        parent,
        open_dashboard,
        show_register
    ):

        super().__init__(
            parent,
            bg="#f5f6fa"
        )

        self.open_dashboard = open_dashboard
        self.show_register = show_register

        self.create_widgets()



    def create_widgets(self):

        tk.Label(
            self,
            text="Smart Finance Login",
            font=("Arial",24,"bold"),
            bg="#f5f6fa"
        ).pack(
            pady=30
        )


        form = tk.Frame(
            self,
            bg="#f5f6fa"
        )

        form.pack()



        tk.Label(
            form,
            text="Username",
            bg="#f5f6fa"
        ).grid(
            row=0,
            column=0,
            pady=10
        )


        self.username = tk.Entry(
            form
        )

        self.username.grid(
            row=0,
            column=1
        )



        tk.Label(
            form,
            text="Password",
            bg="#f5f6fa"
        ).grid(
            row=1,
            column=0,
            pady=10
        )


        self.password = tk.Entry(
            form,
            show="*"
        )

        self.password.grid(
            row=1,
            column=1
        )



        tk.Button(
            self,
            text="Login",
            font=("Arial",14),
            command=self.login
        ).pack(
            pady=15
        )



        tk.Button(
            self,
            text="Create Account",
            command=self.show_register
        ).pack()



    def login(self):

        username = self.username.get()

        password = self.password.get()



        user = get_user(
            username,
            password
        )


        print("LOGIN USER:", user)



        if user:

            set_user(
                user
            )


            messagebox.showinfo(
                "Success",
                "Login Successful"
            )


            self.open_dashboard()



        else:

            messagebox.showerror(
                "Error",
                "Invalid Username or Password"
            )