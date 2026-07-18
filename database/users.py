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
        CREATE TABLE IF NOT EXISTS users
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
        """
    )


def create_user(username, password):

    hashed = hash_password(password)

    execute_query(
        """
        INSERT INTO users
        (
            username,
            password
        )
        VALUES
        (?,?)
        """,
        (
            username,
            hashed
        )
    )


def get_user(username, password):

    hashed = hash_password(password)

    user = fetch_one(
        """
        SELECT *
        FROM users
        WHERE username=?
        AND password=?
        """,
        (
            username,
            hashed
        )
    )

    return user

def username_exists(username):

    user = fetch_one(
        """
        SELECT id
        FROM users
        WHERE username=?
        """,
        (username,)
    )

    return user is not None