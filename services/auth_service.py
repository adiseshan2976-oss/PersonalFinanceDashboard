from database.users import get_user



def login(username,password):

    user = get_user(
        username,
        password
    )


    if user:

        return user


    return None