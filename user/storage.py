from user.base import data

users = []   # this list stores all user objects

def save_user(user):
    users.append(user)

def get_users():
    return users