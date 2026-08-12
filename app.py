from flask import Flask
from models import Reserva
from flask_sqlalchemy import SQLALchemy

app = Flask (__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///reservas.db"
db = SQLAlchemy(app)

@app.route ('/')
def home():
    return 'Sistema de Reservas funcionando!'

if __name__ == '__main__':
    app.run(debug=True)