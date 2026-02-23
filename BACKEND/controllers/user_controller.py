from flask import request, jsonify
from models.user_model import create_user, fetch_users


def add_user():
    data = request.json

    username = data.get("username")
    branch = data.get("branch")

    if not username or not branch:
        return jsonify({"error": "Username and Branch required"}), 400

    user = create_user(username, branch)

    return jsonify({
        "message": "User added successfully",
        "user": user
    }), 201


def get_users():
    users = fetch_users()
    return jsonify(users), 200