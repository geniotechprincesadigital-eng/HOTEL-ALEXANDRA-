from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# BASE DE DATOS
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hotel.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# MODELOS
class Reserva(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    habitacion = db.Column(db.String(50))
    noches = db.Column(db.Integer)
    total = db.Column(db.Integer)

class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    email = db.Column(db.String(100))
    telefono = db.Column(db.String(50))
    pais = db.Column(db.String(50))
    ciudad = db.Column(db.String(50))

# HOME
@app.route('/')
def home():
    return render_template("index.html")

# REGISTRO
@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nuevo = Cliente(
            nombre=request.form['nombre'],
            email=request.form['email'],
            telefono=request.form['telefono'],
            pais=request.form['pais'],
            ciudad=request.form['ciudad']
        )

        db.session.add(nuevo)
        db.session.commit()

        return "Cliente registrado ✔"

    return render_template("registro.html")

# RESERVAS
@app.route('/reservas', methods=['GET', 'POST'])
def reservas():
    if request.method == 'POST':
        nombre = request.form['nombre']
        habitacion = request.form['habitacion']
        noches = int(request.form['noches'])

        precios = {
            "standard": 100000,
            "premium": 200000,
            "suite": 350000
        }

        total = precios[habitacion] * noches

        nueva = Reserva(
            nombre=nombre,
            habitacion=habitacion,
            noches=noches,
            total=total
        )

        db.session.add(nueva)
        db.session.commit()

        return redirect(url_for('admin'))

    return render_template("reservas.html")

# ADMIN
@app.route('/admin')
def admin():
    reservas = Reserva.query.all()
    return render_template("admin.html", reservas=reservas)

# CREAR BD UNA SOLA VEZ
with app.app_context():
    db.create_all()

# RUN UNA SOLA VEZ
if __name__ == "__main__":
    app.run(debug=True)
