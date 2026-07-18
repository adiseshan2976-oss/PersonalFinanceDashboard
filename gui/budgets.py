import tkinter as tk
from tkinter import ttk, messagebox

from database.budget import (
    add_budget,
    delete_budget,
    get_budget_status
)

from gui.session import get_user_id



class Budgets(tk.Frame):

    def __init__(self, parent):

        super().__init__(
            parent,
            bg="#f1f5f9"
        )

        self.create_widgets()



    def create_widgets(self):

        tk.Label(
            self,
            text="💰 Budget Management",
            font=("Arial",26,"bold"),
            bg="#f1f5f9"
        ).pack(
            pady=20
        )



        form = tk.Frame(
            self,
            bg="white",
            bd=2,
            relief="groove"
        )

        form.pack(
            padx=50,
            pady=10
        )



        tk.Label(
            form,
            text="Category",
            bg="white",
            font=("Arial",12)
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=10
        )


        self.category = ttk.Combobox(
            form,
            values=[
                "Food",
                "Travel",
                "Shopping",
                "Bills",
                "Entertainment",
                "Other"
            ],
            width=25
        )

        self.category.grid(
            row=0,
            column=1
        )



        tk.Label(
            form,
            text="Amount",
            bg="white",
            font=("Arial",12)
        ).grid(
            row=1,
            column=0,
            padx=15,
            pady=10
        )


        self.amount = tk.Entry(
            form,
            width=28
        )

        self.amount.grid(
            row=1,
            column=1
        )



        tk.Label(
            form,
            text="Month",
            bg="white",
            font=("Arial",12)
        ).grid(
            row=2,
            column=0,
            padx=15,
            pady=10
        )


        self.month = tk.Entry(
            form,
            width=28
        )

        self.month.grid(
            row=2,
            column=1
        )



        tk.Button(
            self,
            text="Add Budget",
            font=("Arial",13,"bold"),
            bg="#16a34a",
            fg="white",
            command=self.save_budget
        ).pack(
            pady=15
        )



        self.table = ttk.Treeview(
            self,
            columns=(
                "id",
                "category",
                "budget",
                "spent",
                "remaining",
                "status"
            ),
            show="headings"
        )



        for col,title in [

            ("id","ID"),
            ("category","Category"),
            ("budget","Budget"),
            ("spent","Spent"),
            ("remaining","Remaining"),
            ("status","Status")

        ]:

            self.table.heading(
                col,
                text=title
            )

            self.table.column(
                col,
                width=120
            )



        self.table.pack(
            padx=30,
            pady=20,
            fill="both",
            expand=True
        )



        tk.Button(
            self,
            text="Delete Selected",
            font=("Arial",12),
            command=self.delete_selected
        ).pack(
            pady=10
        )


        self.load_budgets()



    def save_budget(self):

        user_id = get_user_id()


        if user_id is None:

            messagebox.showerror(
                "Error",
                "Please login first"
            )

            return


        try:

            add_budget(

                user_id,

                self.category.get(),

                float(
                    self.amount.get()
                ),

                self.month.get()

            )


            self.load_budgets()


            messagebox.showinfo(
                "Success",
                "Budget Added"
            )


        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )



    def load_budgets(self):

        for row in self.table.get_children():

            self.table.delete(row)



        user_id = get_user_id()


        if user_id is None:

            return



        data = get_budget_status(
            user_id
        )


        for row in data:

            self.table.insert(
                "",
                "end",
                values=row
            )



    def delete_selected(self):

        selected = self.table.selection()


        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select budget"
            )

            return



        item = self.table.item(
            selected[0]
        )


        delete_budget(
            item["values"][0]
        )


        self.load_budgets()