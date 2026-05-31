from datetime import date, timedelta

from app import app
from database.db import db

from models.client import Client
from models.policy import Policy


def seed_database():

    with app.app_context():


        db.create_all()

        if Client.query.first():
            print("Database already initialized.")
            return

        # Clientes
        maria = Client(
            name="Maria Rodriguez",
            phone="3001111111",
            email="maria@test.com"
        )

        juan = Client(
            name="Juan Perez",
            phone="3002222222",
            email="juan@test.com"
        )

        ana = Client(
            name="Ana Gomez",
            phone="3003333333",
            email="ana@test.com"
        )

        db.session.add_all([
            maria,
            juan,
            ana
        ])

        db.session.commit()

        today = date.today()

        policies = [

            # Próxima a vencer
            Policy(
                client_id=maria.id,
                policy_type="Auto",
                expiration_date=today + timedelta(days=3)
            ),

            # En ventana crítica
            Policy(
                client_id=juan.id,
                policy_type="Home",
                expiration_date=today - timedelta(days=5)
            ),

            # Perdida
            Policy(
                client_id=ana.id,
                policy_type="Life",
                expiration_date=today - timedelta(days=40)
            ),

            # Activa
            Policy(
                client_id=maria.id,
                policy_type="Health",
                expiration_date=today + timedelta(days=90)
            )
        ]

        db.session.add_all(policies)

        db.session.commit()

        print("Database seeded successfully.")


if __name__ == "__main__":
        seed_database()
