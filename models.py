from extencoes import db

class Reserva(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome_cliente = db.Column(db.String(100), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    data = db.Column(db.String(20), nullable=False)
    quantidade_pessoas = db.Column(db.Integer, nullable=False)
    numero_mesa = db.Column(db.Integer, nullable=False)
    observacao = db.Column(db.String(200), nullable=True)