from config.db import get_users_collection

users_collection = get_users_collection()

def create_user(name, branch):
    user_data = {
        "name": name,
        "branch": branch
    }

    result = users_collection.insert_one(user_data)
    user_data["_id"] = str(result.inserted_id)

    return user_data


def fetch_users():
    users = []
    for user in users_collection.find():
        user["_id"] = str(user["_id"])
        users.append(user)

    return users
