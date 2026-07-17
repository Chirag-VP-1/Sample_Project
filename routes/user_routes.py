from flask import Blueprint, request, jsonify
from services.user_service import (
    create_user,
    get_all_users,
    get_user_by_id,
    update_user,
    delete_user
)

user_bp = Blueprint("user_bp", __name__)


@user_bp.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    user = create_user(data)

    return jsonify({
        "success": True,
        "message": "User created successfully",
        "data": user.to_dict()
    }), 201


@user_bp.route("/users", methods=["GET"])
def get_users():
    users = get_all_users()

    return jsonify({
        "success": True,
        "data": [user.to_dict() for user in users]
    }), 200


@user_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = get_user_by_id(user_id)

    if user is None:
        return jsonify({
            "success": False,
            "message": "User not found"
        }), 404

    return jsonify({
        "success": True,
        "data": user.to_dict()
    }), 200


@user_bp.route("/users/<int:user_id>", methods=["PUT"])
def edit_user(user_id):
    data = request.get_json()

    user = update_user(user_id, data)

    if user is None:
        return jsonify({
            "success": False,
            "message": "User not found"
        }), 404

    return jsonify({
        "success": True,
        "message": "User updated successfully",
        "data": user.to_dict()
    }), 200


@user_bp.route("/users/<int:user_id>", methods=["DELETE"])
def remove_user(user_id):

    user = delete_user(user_id)

    if user is None:
        return jsonify({
            "success": False,
            "message": "User not found"
        }), 404

    return jsonify({
        "success": True,
        "message": "User deleted successfully"
    }), 200