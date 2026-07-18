from database.finance import (
    get_total_income,
    get_total_expense,
    fetch_all
)

from gui.session import get_user_id


def financial_health_score(user_id):
    """
    Returns a score out of 100 based on
    income, expenses and savings.
    """

    income = get_total_income(user_id)
    expense = get_total_expense(user_id)

    if income <= 0:
        return 0

    saving = income - expense

    ratio = saving / income

    score = max(0, min(100, int(ratio * 100)))

    return score


def top_expense_category(user_id):
    """
    Returns the highest expense category.
    """

    rows = fetch_all(
        """
        SELECT
            category,
            SUM(amount)

        FROM transactions

        WHERE
            user_id=?
            AND type='Expense'

        GROUP BY category

        ORDER BY SUM(amount) DESC

        LIMIT 1
        """,
        (user_id,)
    )

    if rows:
        return rows[0]

    return None


def total_savings(user_id):

    income = get_total_income(user_id)
    expense = get_total_expense(user_id)

    return income - expense


def monthly_prediction(user_id):
    """
    Simple prediction using current totals.
    """

    income = get_total_income(user_id)
    expense = get_total_expense(user_id)

    saving = income - expense

    return {
        "income": income,
        "expense": expense,
        "saving": saving
    }


def recent_transactions(user_id, limit=5):

    return fetch_all(
        """
        SELECT
            date,
            category,
            type,
            amount

        FROM transactions

        WHERE user_id=?

        ORDER BY id DESC

        LIMIT ?
        """,
        (user_id, limit)
    )

def budget_status(user_id):
    """
    Returns budget information.
    """

    try:

        rows = fetch_all(
            """
            SELECT
                SUM(amount)

            FROM budgets

            WHERE user_id=?
            """,
            (user_id,)
        )

        budget = rows[0][0] or 0

    except Exception:

        budget = 0

    expense = get_total_expense(user_id)

    remaining = budget - expense

    return {
        "budget": budget,
        "expense": expense,
        "remaining": remaining,
        "over_budget": remaining < 0
    }


def savings_goal_status(user_id):
    """
    Returns savings goal progress.
    """

    try:

        rows = fetch_all(
            """
            SELECT
                SUM(saved),
                SUM(target)

            FROM savings_goals

            WHERE user_id=?
            """,
            (user_id,)
        )

        saved = rows[0][0] or 0
        target = rows[0][1] or 0

    except Exception:

        saved = 0
        target = 0

    progress = 0

    if target > 0:
        progress = (saved / target) * 100

    return {
        "saved": saved,
        "target": target,
        "progress": progress
    }


def expense_by_category(user_id):

    return fetch_all(
        """
        SELECT
            category,
            SUM(amount)

        FROM transactions

        WHERE
            user_id=?
            AND type='Expense'

        GROUP BY category

        ORDER BY SUM(amount) DESC
        """,
        (user_id,)
    )


def ai_finance_summary(user_id):
    """
    Returns a list of dashboard insight strings.
    """

    summary = []

    income = get_total_income(user_id)
    expense = get_total_expense(user_id)
    saving = income - expense

    score = financial_health_score(user_id)

    summary.append(
        f"Income : ₹{income:,.2f}"
    )

    summary.append(
        f"Expense : ₹{expense:,.2f}"
    )

    summary.append(
        f"Savings : ₹{saving:,.2f}"
    )

    summary.append(
        f"Health Score : {score}/100"
    )

    top = top_expense_category(user_id)

    if top:

        summary.append(
            f"Highest Expense: {top[0]} (₹{top[1]:,.2f})"
        )

    budget = budget_status(user_id)

    if budget["budget"] > 0:

        if budget["over_budget"]:

            summary.append(
                f"⚠ Over budget by ₹{abs(budget['remaining']):,.2f}"
            )

        else:

            summary.append(
                f"Budget remaining: ₹{budget['remaining']:,.2f}"
            )

    savings = savings_goal_status(user_id)

    if savings["target"] > 0:

        summary.append(
            f"Savings Goal: {savings['progress']:.1f}% completed"
        )

    return summary

def spending_trend(user_id):
    """
    Returns monthly expense trend.
    """

    rows = fetch_all(
        """
        SELECT
            strftime('%Y-%m', date),
            SUM(amount)

        FROM transactions

        WHERE
            user_id=?
            AND type='Expense'

        GROUP BY strftime('%Y-%m', date)

        ORDER BY strftime('%Y-%m', date)

        """,
        (user_id,)
    )

    return rows



def income_expense_ratio(user_id):

    income = get_total_income(
        user_id
    )

    expense = get_total_expense(
        user_id
    )


    if income == 0:

        return 0


    return (
        expense / income
    ) * 100




def financial_advice(user_id):
    """
    Generates personal finance advice.
    """

    advice = []


    income = get_total_income(
        user_id
    )


    expense = get_total_expense(
        user_id
    )


    saving = income - expense



    if income == 0:

        advice.append(
            "Add income records to get financial advice."
        )

        return advice



    saving_rate = (
        saving / income
    ) * 100



    if saving_rate >= 30:


        advice.append(
            "Excellent saving habit. Keep maintaining this."
        )


    elif saving_rate >= 10:


        advice.append(
            "Good progress. Try increasing your savings."
        )


    else:


        advice.append(
            "Your savings are low. Review unnecessary expenses."
        )



    top = top_expense_category(
        user_id
    )


    if top:


        advice.append(
            f"Reduce spending in {top[0]} category."
        )



    budget = budget_status(
        user_id
    )


    if budget["over_budget"]:


        advice.append(
            "You are over budget. Control your spending."
        )


    else:


        advice.append(
            "You are within your budget."
        )



    return advice




def monthly_finance_report(user_id):

    """
    Complete finance report data.
    """


    income = get_total_income(
        user_id
    )


    expense = get_total_expense(
        user_id
    )


    return {

        "income": income,

        "expense": expense,

        "saving": income - expense,

        "health_score": financial_health_score(
            user_id
        ),

        "top_category": top_expense_category(
            user_id
        ),

        "budget": budget_status(
            user_id
        ),

        "savings_goal": savings_goal_status(
            user_id
        ),

        "advice": financial_advice(
            user_id
        )
    }




def answer_finance_question(
    question,
    user_id
):
    """
    Used by Voice AI.
    """

    question = question.lower()



    if "saving" in question:

        saving = total_savings(
            user_id
        )

        return (
            f"Your total saving is "
            f"{saving:,.2f} rupees."
        )



    elif "health" in question:

        score = financial_health_score(
            user_id
        )

        return (
            f"Your financial health score is "
            f"{score} out of 100."
        )



    elif "budget" in question:

        data = budget_status(
            user_id
        )


        if data["over_budget"]:

            return (
                f"You are over budget by "
                f"{abs(data['remaining']):,.2f} rupees."
            )

        else:

            return (
                f"You have "
                f"{data['remaining']:,.2f} rupees "
                f"remaining in your budget."
            )



    elif "category" in question:

        top = top_expense_category(
            user_id
        )


        if top:

            return (
                f"Your highest expense category is "
                f"{top[0]} with "
                f"{top[1]:,.2f} rupees."
            )


        return "No expense category data found."



    else:

        return None

def ai_command_router(
    question,
    user_id
):
    """
    Main AI question handler.

    Used by Voice Assistant.
    """

    try:

        answer = answer_finance_question(
            question,
            user_id
        )


        if answer:

            return answer



        question = question.lower()



        if "summary" in question or "report" in question:

            report = monthly_finance_report(
                user_id
            )


            return (
                f"Your finance summary is: "
                f"Income {report['income']:,.2f} rupees, "
                f"Expense {report['expense']:,.2f} rupees, "
                f"Savings {report['saving']:,.2f} rupees."
            )



        if "advice" in question:

            advice = financial_advice(
                user_id
            )


            return " ".join(
                advice
            )



        if "transaction" in question:

            data = recent_transactions(
                user_id,
                5
            )


            if not data:

                return (
                    "You have no recent transactions."
                )


            return (
                f"You have {len(data)} recent transactions."
            )



        return (
            "I can help with income, expense, "
            "balance, savings, budget, category, "
            "summary and financial advice."
        )



    except Exception as e:

        print(
            "AI Error:",
            e
        )

        return (
            "Sorry, I could not process your finance question."
        )




def test_finance_ai():

    """
    Quick terminal test.
    """

    user_id = get_user_id()


    if user_id is None:

        user_id = 1



    print(
        "Finance AI Test"
    )


    questions = [

        "What is my income?",

        "What is my expense?",

        "What is my balance?",

        "How much did I save?",

        "What is my financial health?",

        "Give me advice"

    ]



    for q in questions:


        print(
            "\nQuestion:",
            q
        )


        print(
            "Answer:",
            ai_command_router(
                q,
                user_id
            )
        )



if __name__ == "__main__":
    pass