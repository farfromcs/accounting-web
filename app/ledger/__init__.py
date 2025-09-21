from flask import Blueprint

bp = Blueprint("ledger", __name__)

from app.ledger import routes
