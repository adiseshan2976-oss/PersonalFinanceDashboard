import hashlib

from database.database import (
    execute_query,
    fetch_one
)



def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()



def create_users_table():

    execute_query(
        """
        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT,

            email TEXT UNIQUE,

            username TEXT UNIQUE,

            password TEXT

        )
        """
    )



def username_exists(username):

    result = fetch_one(
        """
        SELECT id
        FROM users
        WHERE username=?
        """,
        (
            username,
        )
    )

    return result is not None



def email_exists(email):

    result = fetch_one(
        """
        SELECT id
        FROM users
        WHERE email=?
        """,
        (
            email,
        )
    )

    return result is not None



def create_user(
        name,
        email,
        username,
        password
):

    hashed_password = hash_password(
        password
    )


    execute_query(
        """
        INSERT INTO users
        (
            name,
            email,
            username,
            password
        )

        VALUES (?, ?, ?, ?)

        """,
        (
            name,
            email,
            username,
            hashed_password
        )
    )



def get_user(
        username,
        password
):

    hashed_password = hash_password(
        password
    )


    return fetch_one(
        """
        SELECT *
        FROM users
        WHERE username=?
        AND password=?
        """,
        (
            username,
            hashed_password
        )
    )



def get_profile(user_id):

    return fetch_one(
        """
        SELECT *
        FROM users
        WHERE id=?
        """,
        (
            user_id,
        )
    )



def get_user_by_id(user_id):

    return fetch_one(
        """
        SELECT *
        FROM users
        WHERE id=?
        """,
        (
            user_id,
        )
    )



def update_profile(
        user_id,
        name,
        email,
        username
):

    execute_query(
        """
        UPDATE users

        SET
            name=?,
            email=?,
            username=?

        WHERE id=?

        """,
        (
            name,
            email,
            username,
            user_id
        )
    )



def update_password(
        user_id,
        password
):

    hashed_password = hash_password(
        password
    )


    execute_query(
        """
        UPDATE users

        SET password=?

        WHERE id=?

        """,
        (
            hashed_password,
            user_id
        )
    )



def change_password(
        user_id,
        new_password
):

    hashed_password = hash_password(
        new_password
    )


    execute_query(
        """
        UPDATE users

        SET password=?

        WHERE id=?

        """,
        (
            hashed_password,
            user_id
        )
    )