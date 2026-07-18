import tkinter as tk


class Splash:

    def __init__(self, root, callback):

        self.root = root
        self.callback = callback


        self.window = tk.Toplevel(self.root)

        self.window.title(
            "Smart Finance"
        )


        self.window.geometry(
            "500x400"
        )


        self.window.configure(
            bg="#2563eb"
        )


        self.window.resizable(
            False,
            False
        )


        # center window

        self.window.update_idletasks()

        x = (
            self.window.winfo_screenwidth()
            - 500
        ) // 2

        y = (
            self.window.winfo_screenheight()
            - 400
        ) // 2


        self.window.geometry(
            f"500x400+{x}+{y}"
        )


        self.create_widgets()


        self.window.after(
            2500,
            self.close
        )



    def create_widgets(self):


        tk.Label(
            self.window,
            text="💰",
            font=("Arial",80),
            bg="#2563eb",
            fg="white"
        ).pack(
            pady=40
        )


        tk.Label(
            self.window,
            text="Smart Finance",
            font=("Arial",30,"bold"),
            bg="#2563eb",
            fg="white"
        ).pack()


        tk.Label(
            self.window,
            text="Manage your money smarter",
            font=("Arial",14),
            bg="#2563eb",
            fg="white"
        ).pack(
            pady=10
        )


        tk.Label(
            self.window,
            text="Loading...",
            font=("Arial",12),
            bg="#2563eb",
            fg="white"
        ).pack(
            pady=20
        )



    def close(self):

        self.window.destroy()


        self.callback()