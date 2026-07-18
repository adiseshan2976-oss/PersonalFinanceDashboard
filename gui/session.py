current_user = None


def set_user(user):
    global current_user
    current_user = user
    print("SESSION USER SET:", current_user)


def get_user():
    return current_user


def get_user_id():
    if current_user is None:
        return None

    # supports dictionary result
    if isinstance(current_user, dict):
        return current_user.get("id")

    # supports sqlite tuple result
    if isinstance(current_user, tuple):
        return current_user[0]

    return None