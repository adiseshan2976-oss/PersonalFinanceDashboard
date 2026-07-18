from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet



def create_pdf_report(
    filename,
    income,
    expense,
    balance,
    transactions
):

    doc = SimpleDocTemplate(
        filename
    )


    styles = getSampleStyleSheet()

    content = []


    content.append(
        Paragraph(
            "Smart Finance Report",
            styles["Title"]
        )
    )


    content.append(
        Spacer(1,20)
    )


    content.append(
        Paragraph(
            f"Total Income : ₹ {income:,.2f}",
            styles["Normal"]
        )
    )


    content.append(
        Paragraph(
            f"Total Expense : ₹ {expense:,.2f}",
            styles["Normal"]
        )
    )


    content.append(
        Paragraph(
            f"Balance : ₹ {balance:,.2f}",
            styles["Normal"]
        )
    )


    content.append(
        Spacer(1,20)
    )


    content.append(
        Paragraph(
            "Recent Transactions",
            styles["Heading2"]
        )
    )


    for row in transactions:

        text = (
            f"{row[0]} | "
            f"{row[1]} | "
            f"{row[2]} | "
            f"₹ {row[3]}"
        )


        content.append(
            Paragraph(
                text,
                styles["Normal"]
            )
        )


    doc.build(
        content
    )