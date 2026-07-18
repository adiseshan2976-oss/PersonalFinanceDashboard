import json
import os


SESSION_FILE = "config/session.json"



def save_session(user_id):

    os.makedirs(
        "config",
        exist_ok=True
    )


    with open(
        SESSION_FILE,
        "w"
    ) as file:

        json.dump(
            {
                "user_id": user_id
            },
            file
        )



def load_session():

    if not os.path.exists(
        SESSION_FILE
    ):

        return None


    with open(
        SESSION_FILE,
        "r"
    ) as file:

        data = json.load(
            file
        )


    return data.get(
        "user_id"
    )



def clear_session():

    if os.path.exists(
        SESSION_FILE
    ):

        os.remove(
            SESSION_FILE
        )