current_user = None



def set_user(user):

    global current_user

    current_user = user



def get_user():

    return current_user



def get_user_id():

    if current_user:

        return current_user[0]

    return None