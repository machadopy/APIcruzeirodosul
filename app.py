from flask import Flask, jsonify, request
from routes.user_routes import user_bp

app = Flask(__name__)

app.register_blueprint(user_bp)

@app.route('/', methods=['GET'])
def index():
    return jsonify({
        "mensagem": "Servidor API OK",
        "status": 200
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)