from datetime import datetime

from flask import Blueprint, request, jsonify

from database.db import db
from models.policy import Policy

policies_bp = Blueprint("policies", __name__, url_prefix="/policies")


@policies_bp.route("/poli_test", methods=["GET"])
def policies_test():
    return jsonify({"message": "Policies endpoint working"})


@policies_bp.route("/", methods=["GET"])
def get_policies():

    policies = sorted(Policy.query.all(), key=lambda p: p.priority)

    return jsonify(
        [{**policy.to_dict(), "client_name": policy.client.name} for policy in policies]
    )


@policies_bp.route("/", methods=["POST"])
def create_policy():

    data = request.get_json()

    expiration_date = datetime.strptime(data["expiration_date"], "%Y-%m-%d").date()

    policy = Policy(
        client_id=data["client_id"],
        policy_type=data["policy_type"],
        expiration_date=expiration_date,
    )

    db.session.add(policy)

    db.session.commit()

    return jsonify(policy.to_dict()), 201


@policies_bp.route("/<int:policy_id>/renew", methods=["PUT"])
def renew_policy(policy_id):

    policy = Policy.query.get_or_404(policy_id)

    data = request.get_json()

    new_expiration_date = datetime.strptime(data["expiration_date"], "%Y-%m-%d").date()

    policy.expiration_date = new_expiration_date

    db.session.commit()

    return jsonify(
        {"message": "Policy renewed successfully", "policy": policy.to_dict()}
    )
