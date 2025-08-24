from app.extenshions import *
from flask import Flask
from config import Config
import os
from app.models import User
from flask_login import current_user

def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)

    db.init_app(app)


    from app.auth.routes import auth
    from app.polls.routes import polls_bp
    app.register_blueprint(auth)
    app.register_blueprint(polls_bp)


    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    @app.context_processor
    def inject_user():
        return dict(current_user=current_user)
    
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'



    with app.app_context():
        db.create_all()

    return app

