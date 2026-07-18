import sqlite3


DATABASE = "finance.db"



def get_connection():

    return sqlite3.connect(
        DATABASE
    )



def create_savings_table():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS savings_goals(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            goal_name TEXT,

            target_amount REAL,

            saved_amount REAL

        )
        """
    )


    conn.commit()

    conn.close()





def add_savings_goal(
        user_id,
        goal_name,
        target_amount,
        saved_amount
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO savings_goals
        (
            user_id,
            goal_name,
            target_amount,
            saved_amount
        )

        VALUES(?,?,?,?)

        """,
        (
            user_id,
            goal_name,
            target_amount,
            saved_amount
        )
    )


    conn.commit()

    conn.close()





def get_savings_goals(
        user_id
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT
        id,
        goal_name,
        target_amount,
        saved_amount

        FROM savings_goals

        WHERE user_id=?

        ORDER BY id DESC

        """,
        (user_id,)
    )


    data = cursor.fetchall()


    conn.close()


    return data





def update_saved_amount(
        goal_id,
        saved_amount
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        UPDATE savings_goals

        SET saved_amount=?

        WHERE id=?

        """,
        (
            saved_amount,
            goal_id
        )
    )


    conn.commit()

    conn.close()





def delete_savings_goal(
        goal_id
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        DELETE FROM savings_goals

        WHERE id=?

        """,
        (
            goal_id,
        )
    )


    conn.commit()

    conn.close()