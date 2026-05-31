from database.db import db

class Client(db.Model):
    __tablename__ = "clients"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    phone = db.Column(db.String(20), nullable=False)

    email = db.Column(db.String(120), nullable=True)

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    policies = db.relationship(
        "Policy",
        backref="client",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "created_at": self.created_at
        }