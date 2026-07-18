import tkinter as tk
from tkinter import ttk, messagebox

from database.savings import (
    add_savings_goal,
    get_savings_goals,
    delete_savings_goal
)

from gui.session import get_user_id



class Savings(tk.Frame):

    def __init__(self, parent):

        super().__init__(
            parent,
            bg="#f1f5f9"
        )

        self.create_widgets()



    def create_widgets(self):

        tk.Label(
            self,
            text="🎯 Savings Goals",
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
            text="Goal Name",
            bg="white",
            font=("Arial",12)
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=10
        )


        self.goal_name = tk.Entry(
            form,
            width=28
        )

        self.goal_name.grid(
            row=0,
            column=1
        )



        tk.Label(
            form,
            text="Target Amount",
            bg="white",
            font=("Arial",12)
        ).grid(
            row=1,
            column=0,
            padx=15,
            pady=10
        )


        self.target = tk.Entry(
            form,
            width=28
        )

        self.target.grid(
            row=1,
            column=1
        )



        tk.Label(
            form,
            text="Saved Amount",
            bg="white",
            font=("Arial",12)
        ).grid(
            row=2,
            column=0,
            padx=15,
            pady=10
        )


        self.saved = tk.Entry(
            form,
            width=28
        )

        self.saved.grid(
            row=2,
            column=1
        )



        tk.Button(
            self,
            text="Add Savings Goal",
            font=("Arial",13,"bold"),
            bg="#9333ea",
            fg="white",
            command=self.save_goal
        ).pack(
            pady=15
        )



        self.table = ttk.Treeview(
            self,
            columns=(
                "id",
                "goal",
                "target",
                "saved",
                "remaining",
                "progress"
            ),
            show="headings"
        )



        for col,title in [

            ("id","ID"),
            ("goal","Goal"),
            ("target","Target"),
            ("saved","Saved"),
            ("remaining","Remaining"),
            ("progress","Progress")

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
            text="Delete Goal",
            command=self.delete_selected
        ).pack(
            pady=10
        )


        self.load_goals()



    def save_goal(self):

        user_id = get_user_id()


        if user_id is None:

            messagebox.showerror(
                "Error",
                "Please login first"
            )

            return



        try:

            add_savings_goal(

                user_id,

                self.goal_name.get(),

                float(
                    self.target.get()
                ),

                float(
                    self.saved.get()
                )

            )


            self.load_goals()


            messagebox.showinfo(
                "Success",
                "Savings Goal Added"
            )


        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )



    def load_goals(self):

        for row in self.table.get_children():

            self.table.delete(row)



        user_id = get_user_id()


        if user_id is None:

            return



        goals = get_savings_goals(
            user_id
        )


        for row in goals:

            goal_id = row[0]

            name = row[1]

            target = row[2]

            saved = row[3]


            remaining = target - saved


            if target > 0:

                progress = (
                    saved / target
                ) * 100

            else:

                progress = 0



            self.table.insert(
                "",
                "end",
                values=(

                    goal_id,

                    name,

                    f"₹ {target:,.2f}",

                    f"₹ {saved:,.2f}",

                    f"₹ {remaining:,.2f}",

                    f"{progress:.1f}%"

                )
            )



    def delete_selected(self):

        selected = self.table.selection()


        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select goal"
            )

            return



        item = self.table.item(
            selected[0]
        )


        delete_savings_goal(
            item["values"][0]
        )


        self.load_goals()