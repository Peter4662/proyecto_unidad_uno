from flask import Flask, render_template
from extensions import db
from flask_session import Session
from flask_wtf.csrf import CSRFProtect
from forms.user_forms import DeleteUserForm

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = 'hola123'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:hola123@localhost/app_db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    app.config['SESSION_TYPE'] = 'filesystem'
    Session(app)

    CSRFProtect(app)

    # Inicializamos la BD con la app
    db.init_app(app)

    # Importamos modelos aquí para que SQLAlchemy los conozca
    from models.user import User

    # Registramos los blueprints
    from routes.users import users_bp
    app.register_blueprint(users_bp)

    @app.route('/')
    def home():
        users = User.query.all()
        delete_form = DeleteUserForm()  # <-- aquí lo creas
        return render_template('user_list.html', users=users, delete_form=delete_form)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)