
from flask import Blueprint, request, jsonify
from data.database import users_db, get_next_id

user_bp = Blueprint('user_routes', __name__)

@user_bp.route('/users', methods=['GET'])
def get_users():
    return jsonify(users_db), 200


@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    novo_usuario = {
        "id": get_next_id(),
        "name": data.get('name'),
        "email": data.get('email')
    }

    users_db.append(novo_usuario)

    return jsonify(novo_usuario), 201

@user_bp.route('/users/<int:id>', methods=['GET'])
def get_user_by_id(id):
    for user in users_db:
        if user['id'] == id:
            return jsonify(user), 200
    
    return jsonify({"erro": "Usuário não encontrado."}), 404