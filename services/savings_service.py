from database.database import (
    execute_query,
    fetch_all
)



def add_goal(goal, target):

    execute_query(
        """
        INSERT INTO savings
        (goal, target, saved)

        VALUES (?, ?, 0)

        """,
        (
            goal,
            target
        )
    )



def get_goals():

    return fetch_all(
        """
        SELECT *
        FROM savings
        ORDER BY id DESC
        """
    )



def update_saved(goal_id, amount):

    execute_query(
        """
        UPDATE savings

        SET saved = saved + ?

        WHERE id = ?

        """,
        (
            amount,
            goal_id
        )
    )



def delete_goal(goal_id):

    execute_query(
        """
        DELETE FROM savings
        WHERE id=?
        """,
        (goal_id,)
    )