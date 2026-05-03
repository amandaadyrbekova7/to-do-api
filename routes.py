from flask import Blueprint, request
from models import Task, User
from database import db

from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity
)

task_bp = Blueprint('tasks', __name__)

# -----------------------
# REGISTER
# -----------------------
@task_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    if not data or not data.get('username') or not data.get('password'):
        return {"error": "Username and password required"}, 400

    if User.query.filter_by(username=data['username']).first():
        return {"error": "User already exists"}, 400

    hashed_password = generate_password_hash(data['password'])

    user = User(
        username=data['username'],
        password=hashed_password
    )

    db.session.add(user)
    db.session.commit()

    return {"message": "User created"}, 201


# -----------------------
# LOGIN
# -----------------------
@task_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    if not data or not data.get('username') or not data.get('password'):
        return {"error": "Username and password required"}, 400

    user = User.query.filter_by(username=data['username']).first()

    if not user or not check_password_hash(user.password, data['password']):
        return {"error": "Invalid credentials"}, 401

    token = create_access_token(identity=str(user.id))

    return {"token": token}


# -----------------------
# TASKS (PROTECTED)
# -----------------------

@task_bp.route('/tasks', methods=['POST'])
@jwt_required()
def create_task():
    data = request.get_json()
    user_id = get_jwt_identity()

    if not data or not data.get('title'):
        return {"error": "Title is required"}, 400

    task = Task(
        title=data['title'],
        description=data.get('description'),
        status=data.get('status', 'todo'),
        user_id=user_id
    )

    db.session.add(task)
    db.session.commit()

    # 🔥 ВАЖНО: ЭТО ОБЯЗАТЕЛЬНО
    return task.to_dict(), 201


@task_bp.route('/tasks', methods=['GET'])
@jwt_required()
def get_tasks():
    user_id = get_jwt_identity()

    tasks = Task.query.filter_by(user_id=user_id).all()
    return [task.to_dict() for task in tasks]


@task_bp.route('/tasks/<int:id>', methods=['GET'])
@jwt_required()
def get_task(id):
    user_id = get_jwt_identity()

    task = Task.query.filter_by(id=id, user_id=user_id).first()

    if not task:
        return {"error": "Task not found"}, 404

    return task.to_dict()


@task_bp.route('/tasks/<int:id>', methods=['PUT'])
@jwt_required()
def update_task(id):
    user_id = get_jwt_identity()

    task = Task.query.filter_by(id=id, user_id=user_id).first()

    if not task:
        return {"error": "Task not found"}, 404

    data = request.get_json()

    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.completed = data.get('completed', task.completed)
    task.status = data.get('status', task.status)

    db.session.commit()

    return task.to_dict()


@task_bp.route('/tasks/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_task(id):
    user_id = get_jwt_identity()

    task = Task.query.filter_by(id=id, user_id=user_id).first()

    if not task:
        return {"error": "Task not found"}, 404

    db.session.delete(task)
    db.session.commit()

    return {"message": "Task deleted"}