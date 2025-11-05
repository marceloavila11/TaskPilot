# /routes/tasks.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Task

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/', methods=['GET'])
@jwt_required()
def get_tasks():
    user_id = int(get_jwt_identity())
    tasks = Task.query.filter_by(user_id=user_id).all()
    return jsonify([
        {'id': t.id, 'title': t.title, 'description': t.description, 'completed': t.completed}
        for t in tasks
    ])

@tasks_bp.route('/', methods=['POST'])
@jwt_required()
def create_task():
    data = request.get_json()
    user_id = int(get_jwt_identity())
    task = Task(title=data['title'], description=data.get('description', ''), user_id=user_id)
    db.session.add(task)
    db.session.commit()
    return jsonify({'msg': 'Tarea creada'}), 201

@tasks_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_task(id):
    user_id = int(get_jwt_identity())
    task = Task.query.filter_by(id=id, user_id=user_id).first()
    if not task:
        return jsonify({'msg': 'No encontrada'}), 404

    data = request.get_json()
    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.completed = data.get('completed', task.completed)
    db.session.commit()
    return jsonify({'msg': 'Tarea actualizada'})

@tasks_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_task(id):
    user_id = int(get_jwt_identity())
    task = Task.query.filter_by(id=id, user_id=user_id).first()
    if not task:
        return jsonify({'msg': 'No encontrada'}), 404
    db.session.delete(task)
    db.session.commit()
    return jsonify({'msg': 'Tarea eliminada'})
