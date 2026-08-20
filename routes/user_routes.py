
from flask import Blueprint, request, jsonify
from data.database import users_db, get_next_id

user_bp = Blueprint('user_routes', __name__)

@user_bp.route('/users', methods=['GET'])
def get_users():
    return jsonify(users_db), 200


@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    if not data:
        return jsonify({"error": "O corpo da requisição está ausente ou em formato inválido."}), 400

    name = data.get('name')
    email = data.get('email')

    if not name or not str(name).strip():
        return jsonify({"error": "O campo 'name' é obrigatório e não pode estar vazio."}), 400
        
    if not email or not str(email).strip():
        return jsonify({"error": "O campo 'email' é obrigatório e não pode estar vazio."}), 400

    novo_usuario = {
        "id": get_next_id(),
        "name": str(name).strip(),
        "email": str(email).strip()
    }

    users_db.append(novo_usuario)

    return jsonify({"data": novo_usuario}), 201

@user_bp.route('/users/<int:id>', methods=['GET'])
def get_user_by_id(id):
    for user in users_db:
        if user['id'] == id:
            return jsonify(user), 200
    
    return jsonify({"erro": "Usuário não encontrado."}), 404

@user_bp.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()
    
    for indice, user in enumerate(users_db):
        if user['id'] == id:
            users_db[indice]['name'] = data.get('name', user['name'])
            users_db[indice]['email'] = data.get('email', user['email'])
            
            return jsonify(users_db[indice]), 200
            
    return jsonify({"erro": "Usuário não encontrado para atualização."}), 404


@user_bp.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    for indice, user in enumerate(users_db):
        if user['id'] == id:
            del users_db[indice]
            
            return jsonify({"mensagem": "Usuário removido com sucesso."}), 200
            
