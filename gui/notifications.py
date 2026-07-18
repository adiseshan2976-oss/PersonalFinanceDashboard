import tkinter as tk


class Notifications(tk.Frame):

    def __init__(self, parent, messages):

        super().__init__(
            parent,
            bg="#f1f5f9"
        )


        self.messages = messages


        self.create_widgets()



    def create_widgets(self):


        tk.Label(
            self,
            text="🔔 Notifications",
            font=("Arial",28,"bold"),
            bg="#f1f5f9"
        ).pack(
            pady=20
        )



        box = tk.Frame(
            self,
            bg="white",
            bd=2,
            relief="ridge"
        )


        box.pack(
            padx=50,
            pady=20,
            fill="both",
            expand=True
        )



        if self.messages:


            for msg in self.messages:


                tk.Label(
                    box,
                    text=msg,
                    font=("Arial",14),
                    bg="white",
                    anchor="w"
                ).pack(
                    fill="x",
                    padx=20,
                    pady=10
                )


        else:


            tk.Label(
                box,
                text="No notifications 🎉",
                font=("Arial",16),
                bg="white"
            ).pack(
                pady=30
            )