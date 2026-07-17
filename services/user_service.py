from database.db import db
from models.user_model import User

def create_user(data):
    user = User(
        name=data["name"],
        age=data["age"],
        hobbies=data["hobbies"]
    )

    db.session.add(user)
    db.session.commit()

    return user

def get_all_users():
    users = User.query.all()
    return users


def get_user_by_id(user_id):
    user = User.query.get(user_id)
    return user

def update_user(user_id, data):
    user = User.query.get(user_id)

    if user is None:
        return None

    user.name = data["name"]
    user.age = data["age"]
    user.hobbies = data["hobbies"]

    db.session.commit()

    return user

def delete_user(user_id):
    user = User.query.get(user_id)

    if user is None:
        return None

    db.session.delete(user)
    db.session.commit()

    return user