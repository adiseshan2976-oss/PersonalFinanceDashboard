import tkinter as tk
import subprocess
import threading

from database.finance import (
    get_total_income,
    get_total_expense
)

from gui.session import get_user_id

from utils.voice import (
    record_voice,
    speech_to_text
)



class AIAssistant(tk.Frame):


    def __init__(self, parent):

        super().__init__(
            parent,
            bg="#f1f5f9"
        )

        self.last_answer = ""

        self.create_widgets()



    def create_widgets(self):


        tk.Label(
            self,
            text="🤖 Smart Finance AI",
            font=("Arial",30,"bold"),
            bg="#f1f5f9"
        ).pack(
            pady=20
        )



        self.chat = tk.Text(
            self,
            height=20,
            width=80,
            font=("Arial",13)
        )

        self.chat.pack(
            padx=40,
            pady=20
        )


        self.chat.insert(
            "end",
            "AI: Hello! Ask me your finance question.\n\n"
        )


        self.chat.config(
            state="disabled"
        )



        bottom = tk.Frame(
            self,
            bg="#f1f5f9"
        )

        bottom.pack()



        self.entry = tk.Entry(
            bottom,
            width=40,
            font=("Arial",13)
        )

        self.entry.pack(
            side="left",
            padx=5
        )



        tk.Button(
            bottom,
            text="Send 🚀",
            command=self.ask
        ).pack(
            side="left",
            padx=5
        )



        tk.Button(
            bottom,
            text="🎙️ Voice",
            command=self.voice_start
        ).pack(
            side="left",
            padx=5
        )



        tk.Button(
            bottom,
            text="🔊 Speak",
            command=self.speak_last
        ).pack(
            side="left",
            padx=5
        )



    def add_message(self,text):


        self.chat.config(
            state="normal"
        )


        self.chat.insert(
            "end",
            text + "\n\n"
        )


        self.chat.config(
            state="disabled"
        )


        self.chat.see(
            "end"
        )



    def ask(self):


        question = self.entry.get()


        if not question:

            return


        self.entry.delete(
            0,
            "end"
        )


        self.add_message(
            "You: " + question
        )


        answer = self.generate_answer(
            question.lower()
        )


        self.last_answer = answer


        self.add_message(
            "AI: " + answer
        )



    def voice_start(self):


        thread = threading.Thread(
            target=self.voice_process
        )


        thread.start()



    def voice_process(self):


        self.add_message(
            "🎙️ Listening..."
        )


        record_voice()


        text = speech_to_text()



        self.entry.delete(
            0,
            "end"
        )


        self.entry.insert(
            0,
            text
        )


        self.add_message(
            "You: " + text
        )


        answer = self.generate_answer(
            text.lower()
        )


        self.last_answer = answer


        self.add_message(
            "AI: " + answer
        )


        self.speak_last()



    def speak_last(self):


        if self.last_answer:


            subprocess.call(
                [
                    "say",
                    self.last_answer
                ]
            )



    def generate_answer(self,question):


        user_id = get_user_id()


        if user_id is None:

            user_id = 1



        income = get_total_income(
            user_id
        )


        expense = get_total_expense(
            user_id
        )


        balance = income - expense



        if "income" in question:

            return f"Your total income is {income} rupees."



        if "expense" in question or "spent" in question:

            return f"Your total expense is {expense} rupees."



        if "balance" in question:

            return f"Your current balance is {balance} rupees."



        if "save" in question:

            return "Try saving twenty percent of your income every month."



        return (
            "I can help with income, "
            "expenses, balance and savings."
        )