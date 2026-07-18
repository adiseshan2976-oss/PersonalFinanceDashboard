import customtkinter as ctk

from services.report_service import (
    get_report_data,
    export_excel
)


from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph
)

from reportlab.lib.styles import getSampleStyleSheet



class Reports(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.create_ui()



    def create_ui(self):

        title = ctk.CTkLabel(
            self,
            text="Financial Reports",
            font=("Arial",32,"bold")
        )

        title.pack(
            pady=30
        )


        data = get_report_data()


        ctk.CTkLabel(
            self,
            text=f"Total Income : ₹ {data['income']:,.2f}",
            font=("Arial",20)
        ).pack(
            pady=10
        )


        ctk.CTkLabel(
            self,
            text=f"Total Expense : ₹ {data['expense']:,.2f}",
            font=("Arial",20)
        ).pack(
            pady=10
        )


        ctk.CTkLabel(
            self,
            text=f"Balance : ₹ {data['balance']:,.2f}",
            font=("Arial",24,"bold")
        ).pack(
            pady=10
        )



        ctk.CTkButton(
            self,
            text="Export PDF",
            command=self.export_pdf
        ).pack(
            pady=15
        )



        ctk.CTkButton(
            self,
            text="Export Excel",
            command=export_excel
        ).pack(
            pady=15
        )



    def export_pdf(self):

        data = get_report_data()


        pdf = SimpleDocTemplate(
            "finance_report.pdf"
        )


        styles = getSampleStyleSheet()


        content = []


        content.append(
            Paragraph(
                "Personal Finance Report",
                styles["Title"]
            )
        )


        content.append(
            Paragraph(
                f"Income: ₹ {data['income']:,.2f}",
                styles["Normal"]
            )
        )


        content.append(
            Paragraph(
                f"Expense: ₹ {data['expense']:,.2f}",
                styles["Normal"]
            )
        )


        content.append(
            Paragraph(
                f"Balance: ₹ {data['balance']:,.2f}",
                styles["Normal"]
            )
        )


        pdf.build(
            content
        )