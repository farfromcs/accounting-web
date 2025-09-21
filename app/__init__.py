from flask import Flask
from flask_migrate import Migrate
from flask_login import LoginManager

migrate = Migrate()
login_manager = LoginManager()


def create_app():
    app = Flask(__name__)
    
    # Set default configuration
    app.config['SECRET_KEY'] = 'dev-only-change-me'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///accounting_web.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Try to load from environment variables
    import os
    if os.path.exists('.flask_env'):
        with open('.flask_env', 'r') as f:
            for line in f:
                if line.strip() and not line.startswith('#'):
                    key, value = line.strip().split('=', 1)
                    app.config[key] = value
    
    # Import db from models to avoid circular imports
    from app.models import db, User
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Register blueprints
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")
    
    from app.ledger import bp as ledger_bp
    app.register_blueprint(ledger_bp, url_prefix="/ledger")
    
    # Add root route
    @app.route("/")
    def root():
        from flask import redirect, url_for
        from flask_login import current_user
        if current_user.is_authenticated:
            return redirect(url_for("ledger.index"))
        else:
            return redirect(url_for("auth.login"))
    
    return app
