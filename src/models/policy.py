from datetime import date

from database.db import db

from services.policy_service import calculate_policy_status


class Policy(db.Model):
    __tablename__ = "policies"

    id = db.Column(db.Integer, primary_key=True)

    client_id = db.Column(db.Integer, db.ForeignKey("clients.id"), nullable=False)

    policy_type = db.Column(db.String(50), nullable=False)

    expiration_date = db.Column(db.Date, nullable=False)

    last_management_at = db.Column(db.DateTime, nullable=True)

    created_at = db.Column(db.DateTime, server_default=db.func.now())

    managements = db.relationship(
        "Management", backref="policy", lazy=True, cascade="all, delete-orphan"
    )

    @property
    def is_managed(self):
        return self.last_management_at is not None

    @property
    def priority(self):

        if self.status == "grace_period":
            return 1

        if self.status == "expiring_soon":
            return 2

        if self.status == "active":
            return 3

        return 4

    @property
    def days_to_expiration(self):
        return (self.expiration_date - date.today()).days

    @property
    def status(self):
        return calculate_policy_status(self.expiration_date)

    def to_dict(self):
        return {
            "id": self.id,
            "client_id": self.client_id,
            "policy_type": self.policy_type,
            "expiration_date": self.expiration_date.isoformat(),
            "days_to_expiration": self.days_to_expiration,
            "status": self.status,
            "priority": self.priority,
            "is_managed": self.is_managed,
            "last_management_at": (
                self.last_management_at.isoformat() if self.last_management_at else None
            ),
            "created_at": self.created_at,
        }
