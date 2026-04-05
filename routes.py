from flask import request, jsonify, Blueprint
from extensions import db
from models import User, Record
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from collections import defaultdict
from datetime import datetime

user_routes = Blueprint("user_routes", __name__)

# ---------------- REGISTER ----------------

@user_routes.route("/register", methods=["POST"])
def register_user():

    data = request.get_json()

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role", "viewer")

    if not username or not email or not password:
        return jsonify({
            "message": "Missing required fields"
        }), 400

    existing_user = User.query.filter_by(
        email=email
    ).first()

    if existing_user:
        return jsonify({
            "message": "User already exists"
        }), 409

    hashed_password = generate_password_hash(password)

    new_user = User(
        username=username,
        email=email,
        password=hashed_password,
        role=role
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "message": "User registered successfully"
    }), 201


# ---------------- LOGIN ----------------

@user_routes.route("/login", methods=["POST"])
def login_user():

    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({
            "message": "Missing email or password"
        }), 400

    user = User.query.filter_by(
        email=email
    ).first()

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    if not check_password_hash(
        user.password,
        password
    ):
        return jsonify({
            "message": "Invalid password"
        }), 401

    if user.status != "active":
        return jsonify({
            "message": "User inactive"
        }), 403

    # 🔥 Store identity as STRING (Best practice)
    access_token = create_access_token(
        identity=str(user.id)
    )

    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "role": user.role
    }), 200


# ---------------- PROFILE ----------------

@user_routes.route("/profile", methods=["GET"])
@jwt_required()
def get_profile():

    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    return jsonify({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "role": user.role
    }), 200


# ---------------- ADD RECORD ----------------

@user_routes.route("/records", methods=["POST"])
@jwt_required()
def add_record():

    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)

    if user.role != "admin":
        return jsonify({
            "message": "Only admin can add records"
        }), 403

    data = request.get_json()

    amount = data.get("amount")
    category = data.get("category")
    description = data.get("description")
    record_type = data.get("type")
    date_str = data.get("date")

    date = datetime.strptime(
        date_str,
        "%Y-%m-%d"
    ) if date_str else datetime.utcnow()

    new_record = Record(
        amount=amount,
        category=category,
        description=description,
        type=record_type,
        date=date,  # 🔥 fixed missing date
        user_id=user_id
    )

    db.session.add(new_record)
    db.session.commit()

    return jsonify({
        "message": "Record added successfully"
    }), 201


# ---------------- GET RECORDS ----------------

@user_routes.route("/records", methods=["GET"])
@jwt_required()
def get_records():

    user_id = int(get_jwt_identity())

    records = Record.query.filter_by(
        user_id=user_id
    ).all()

    output = []

    for record in records:

        output.append({
            "id": record.id,
            "amount": record.amount,
            "category": record.category,
            "description": record.description,
            "type": record.type,
            "date": record.date.strftime("%Y-%m-%d")
        })

    return jsonify(output), 200


# ---------------- UPDATE RECORD ----------------

@user_routes.route("/records/<int:record_id>", methods=["PUT"])
@jwt_required()
def update_record(record_id):

    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)

    if user.role != "admin":
        return jsonify({
            "message": "Only admin can update records"
        }), 403

    data = request.get_json()

    record = Record.query.filter_by(
        id=record_id,
        user_id=user_id
    ).first()

    if not record:
        return jsonify({
            "message": "Record not found"
        }), 404

    record.amount = data.get("amount", record.amount)
    record.category = data.get("category", record.category)
    record.description = data.get("description", record.description)
    record.type = data.get("type", record.type)

    db.session.commit()

    return jsonify({
        "message": "Record updated successfully"
    }), 200


# ---------------- DELETE RECORD ----------------

@user_routes.route("/records/<int:record_id>", methods=["DELETE"])
@jwt_required()
def delete_record(record_id):

    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)

    if user.role != "admin":
        return jsonify({
            "message": "Only admin can delete records"
        }), 403

    record = Record.query.filter_by(
        id=record_id,
        user_id=user_id
    ).first()

    if not record:
        return jsonify({
            "message": "Record not found"
        }), 404

    db.session.delete(record)
    db.session.commit()

    return jsonify({
        "message": "Record deleted successfully"
    }), 200