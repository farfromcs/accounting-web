from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import func

db = SQLAlchemy()


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    txns = db.relationship("Txn", backref="user", cascade="all, delete-orphan")
    budgets = db.relationship("Budget", backref="user", cascade="all, delete-orphan")
    
    def set_password(self, raw):
        self.password_hash = generate_password_hash(raw)
    
    def check_password(self, raw):
        return check_password_hash(self.password_hash, raw)


class Txn(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id", ondelete="CASCADE"), nullable=False)
    ts = db.Column(db.DateTime, default=func.now(), nullable=False)
    amount_cents = db.Column(db.Integer, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    note = db.Column(db.String(200))
    is_income = db.Column(db.Boolean, nullable=False)


class Budget(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey("user.id", ondelete="CASCADE"), primary_key=True)
    category = db.Column(db.String(50), primary_key=True)
    amount_cents = db.Column(db.Integer, nullable=False)
    period = db.Column(db.String(20), default="monthly")
