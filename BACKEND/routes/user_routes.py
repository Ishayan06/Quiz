from flask import Blueprint
from controllers.user_controller import add_user, get_users

user_bp = Blueprint("user_bp", __name__)

user_bp.route("/add-user", methods=["POST"])(add_user)
user_bp.route("/users", methods=["GET"])(get_users)
