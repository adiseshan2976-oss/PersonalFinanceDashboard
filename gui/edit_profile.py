import tkinter as tk
from tkinter import messagebox

from gui.session import get_user, set_user

from database.users import (
    update_profile,
    change_password,
    get_profile
)



class EditProfile(tk.Frame):

    def __init__(
        self,
        parent,
        back
    ):

        super().__init__(
            parent,
            bg="#f5f6fa"
        )


        self.back = back

        self.create_widgets()



    def create_widgets(self):

        user = get_user()



        title = tk.Label(
            self,
            text="Edit Profile",
            font=("Arial",24,"bold"),
            bg="#f5f6fa"
        )

        title.pack(
            pady=30
        )



        form = tk.Frame(
            self,
            bg="#f5f6fa"
        )

        form.pack()



        # Name

        tk.Label(
            form,
            text="Name",
            bg="#f5f6fa"
        ).grid(
            row=0,
            column=0,
            pady=10
        )


        self.name = tk.Entry(
            form
        )

        self.name.grid(
            row=0,
            column=1
        )


        self.name.insert(
            0,
            user[1]
        )



        # Email

        tk.Label(
            form,
            text="Email",
            bg="#f5f6fa"
        ).grid(
            row=1,
            column=0,
            pady=10
        )


        self.email = tk.Entry(
            form
        )

        self.email.grid(
            row=1,
            column=1
        )


        self.email.insert(
            0,
            user[2]
        )



        # Password

        tk.Label(
            form,
            text="New Password",
            bg="#f5f6fa"
        ).grid(
            row=2,
            column=0,
            pady=10
        )


        self.password = tk.Entry(
            form,
            show="*"
        )

        self.password.grid(
            row=2,
            column=1
        )



        tk.Button(
            self,
            text="Save Changes",
            font=("Arial",14),
            command=self.save
        ).pack(
            pady=20
        )



        tk.Button(
            self,
            text="Back",
            command=self.back
        ).pack()



    def save(self):

        user = get_user()


        try:


            update_profile(
                user[0],
                self.name.get(),
                self.email.get()
            )



            if self.password.get():


                change_password(
                    user[0],
                    self.password.get()
                )



            updated_user = get_profile(
                user[0]
            )


            set_user(
                updated_user
            )


            messagebox.showinfo(
                "Success",
                "Profile Updated"
            )


        except Exception as e:


            messagebox.showerror(
                "Error",
                str(e)
            )