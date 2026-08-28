from flask import Flask
from models import Reserva
from flask import request, jsonify
from extencoes import db

app = Flask (__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///reservas.db"
db.init_app(app)

@app.route ('/')
def home():
    return 'Sistema de Reservas funcionando!'

@app.route('/reserva', methods=['POST'])
def criar_reserva():
    dados = request.get_json()
    nova_reserva = Reserva(
        nome_cliente=dados['nome_cliente'],
        telefone=dados['telefone'],
        data=dados['data'],
        quantidade_pessoas=dados['quantidade_pessoas'],
        numero_mesa=dados['numero_mesa'],
        observacao=dados.get('observacao', '')
    )
    db.session.add(nova_reserva)
    db.session.commit()
    return jsonify({'mensagem': 'Reserva criada com sucesso!'})

if __name__ == '__main__':
    app.run(debug=True)