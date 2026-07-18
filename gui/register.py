import tkinter as tk
from tkinter import messagebox

from database.users import (
    create_user,
    username_exists
)



class Register(tk.Frame):

    def __init__(
        self,
        parent,
        back_to_login
    ):

        super().__init__(
            parent,
            bg="#f5f6fa"
        )

        self.back_to_login = back_to_login

        self.create_widgets()



    def create_widgets(self):


        title = tk.Label(
            self,
            text="Create Account",
            font=("Arial",24,"bold"),
            bg="#f5f6fa"
        )

        title.pack(
            pady=20
        )



        form = tk.Frame(
            self,
            bg="#f5f6fa"
        )

        form.pack(
            pady=10
        )



        # Name

        tk.Label(
            form,
            text="Name",
            bg="#f5f6fa"
        ).grid(
            row=0,
            column=0,
            pady=8
        )


        self.name = tk.Entry(
            form
        )

        self.name.grid(
            row=0,
            column=1
        )



        # Email

        tk.Label(
            form,
            text="Email",
            bg="#f5f6fa"
        ).grid(
            row=1,
            column=0,
            pady=8
        )


        self.email = tk.Entry(
            form
        )

        self.email.grid(
            row=1,
            column=1
        )



        # Username

        tk.Label(
            form,
            text="Username",
            bg="#f5f6fa"
        ).grid(
            row=2,
            column=0,
            pady=8
        )


        self.username = tk.Entry(
            form
        )

        self.username.grid(
            row=2,
            column=1
        )



        # Password

        tk.Label(
            form,
            text="Password",
            bg="#f5f6fa"
        ).grid(
            row=3,
            column=0,
            pady=8
        )


        self.password = tk.Entry(
            form,
            show="*"
        )

        self.password.grid(
            row=3,
            column=1
        )



        tk.Button(
            self,
            text="Create Account",
            font=("Arial",14),
            command=self.register
        ).pack(
            pady=15
        )



        tk.Button(
            self,
            text="Back to Login",
            command=self.back_to_login
        ).pack()



    def register(self):

        try:

            if username_exists(
                self.username.get()
            ):

                messagebox.showerror(
                    "Error",
                    "Username already exists"
                )

                return



            create_user(
                self.name.get(),
                self.email.get(),
                self.username.get(),
                self.password.get()
            )


            messagebox.showinfo(
                "Success",
                "Account Created"
            )


            self.back_to_login()



        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )