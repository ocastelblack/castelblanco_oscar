from database.db import db

class Management(db.Model):
    __tablename__ = "managements"

    id = db.Column(db.Integer, primary_key=True)

    policy_id = db.Column(
        db.Integer,
        db.ForeignKey("policies.id"),
        nullable=False
    )

    action = db.Column(
        db.String(50),
        nullable=False
    )

    notes = db.Column(
        db.Text,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    def to_dict(self):
        return {
            "id": self.id,
            "policy_id": self.policy_id,
            "action": self.action,
            "notes": self.notes,
            "created_at": self.created_at
        }