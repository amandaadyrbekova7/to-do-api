from flask import Flask
from database import db
from routes import task_bp
from flask_jwt_extended import JWTManager

app = Flask(__name__)

# 📌 настройки
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'super-secret-key'

# 📌 инициализация
db.init_app(app)
jwt = JWTManager(app)

# 📌 маршруты
app.register_blueprint(task_bp)

# 📌 создание таблиц
with app.app_context():
    db.drop_all()
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)