from flask import Blueprint, request, jsonify

from database.db import db
from models.management import Management
from datetime import datetime

from models.policy import Policy

managements_bp = Blueprint(
    "managements",
    __name__,
    url_prefix="/managements"
)


@managements_bp.route("/manag_test", methods=["GET"])
def get_managements_test():
    return jsonify({
        "message": "Managements endpoint working"
    })

@managements_bp.route("/", methods=["POST"])
def create_management():

    data = request.get_json()

    management = Management(
    policy_id=data["policy_id"],
    action=data["action"],
    notes=data.get("notes"),
    )

    db.session.add(management)

    policy = Policy.query.get(data["policy_id"])

    policy.last_management_at = datetime.utcnow()

    db.session.commit()

    return jsonify(management.to_dict()), 201

@managements_bp.route("/policy/<int:policy_id>", methods=["GET"])
def get_policy_managements(policy_id):

    managements = Management.query.filter_by(
        policy_id=policy_id
    ).all()

    return jsonify([
        management.to_dict()
        for management in managements
    ])