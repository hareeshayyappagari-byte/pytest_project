users = {}

def add_user(username, pwd):
    if not username or not pwd:
        raise ValueError("Invalid input")
    users[username] = pwd

def get_user(username):
    return users.get(username)

def remove_user(username):
    users.pop(username, None)

def login(username, pwd):
    return users.get(username) == pwd

def change_password(username, old_pwd, new_pwd):
    if username not in users:
        return False
    if users[username] != old_pwd:
        return False
    users[username] = new_pwd
    return True