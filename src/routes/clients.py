from flask import Blueprint, request, jsonify

from database.db import db
from models.client import Client

clients_bp = Blueprint(
    "clients",
    __name__,
    url_prefix="/clients"
)

@clients_bp.route("/clients_test", methods=["GET"])
def clients_test():
    return jsonify({
        "message": "Clients endpoint working"
    })

@clients_bp.route("/", methods=["GET"])
def get_clients():

    clients = Client.query.all()

    return jsonify([
        client.to_dict()
        for client in clients
    ])

@clients_bp.route("/", methods=["POST"])
def create_client():

    data = request.get_json()

    client = Client(
        name=data["name"],
        phone=data["phone"],
        email=data.get("email")
    )

    db.session.add(client)

    db.session.commit()

    return jsonify(client.to_dict()), 201