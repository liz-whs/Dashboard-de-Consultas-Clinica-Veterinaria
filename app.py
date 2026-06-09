import os
from datetime import datetime, timedelta
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "intelly_secret_key_for_flash_messages"

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'clinica.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Tutor(db.Model):
    __tablename__ = 'tutores'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    cpf = db.Column(db.String(14), unique=True, nullable=False)
    telefone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    endereco = db.Column(db.String(200))
    animais = db.relationship('Animal', backref='tutor', cascade="all, delete-orphan", lazy=True)
    consultas = db.relationship('Consulta', backref='tutor', cascade="all, delete-orphan", lazy=True)

class Animal(db.Model):
    __tablename__ = 'animais'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    especie = db.Column(db.String(50), nullable=False)
    raca = db.Column(db.String(50))
    idade = db.Column(db.String(20))
    peso = db.Column(db.String(20))
    sexo = db.Column(db.String(20))
    tutor_id = db.Column(db.Integer, db.ForeignKey('tutores.id'), nullable=False)
    consultas = db.relationship('Consulta', backref='animal', cascade="all, delete-orphan", lazy=True)

class Veterinario(db.Model):
    __tablename__ = 'veterinarios'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    crmv = db.Column(db.String(20), unique=True, nullable=False)
    especialidade = db.Column(db.String(100))
    telefone = db.Column(db.String(20))
    horarios_disponiveis = db.Column(db.Text) 
    consultas = db.relationship('Consulta', backref='veterinario', lazy=True)

class Consulta(db.Model):
    __tablename__ = 'consultas'
    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.String(10), nullable=False)        
    hora = db.Column(db.String(5), nullable=False)         
    tipo = db.Column(db.String(50), nullable=False)         
    sala = db.Column(db.String(50))                        
    status = db.Column(db.String(30), default="Agendada")   
    cor_badge = db.Column(db.String(20), default="pink")    
    tutor_id = db.Column(db.Integer, db.ForeignKey('tutores.id'), nullable=False)
    animal_id = db.Column(db.Integer, db.ForeignKey('animais.id'), nullable=False)
    veterinario_id = db.Column(db.Integer, db.ForeignKey('veterinarios.id'), nullable=False)

@app.route('/')
def index():
    data_param = request.args.get('data')
    if data_param:
        try:
            data_foco = datetime.strptime(data_param, '%Y-%m-%d')
        except ValueError:
            data_foco = datetime.today()
    else:
        data_foco = datetime.today()
    segunda = data_foco - timedelta(days=data_foco.weekday())
    
    semana_dias = []
    nomes_pt = ['SEG', 'TER', 'QUA', 'QUI', 'SEX', 'SÁB', 'DOM']
    dias_agendamentos = {}
    
    for i in range(7):
        dia_aux = segunda + timedelta(days=i)
        iso_date = dia_aux.strftime('%Y-%m-%d')
        label_date = f"{nomes_pt[i]} {dia_aux.strftime('%d/%m')}"
        
        semana_dias.append({'iso': iso_date, 'label': label_date})
        dias_agendamentos[iso_date] = Consulta.query.filter_by(data=iso_date).all()

    return render_template(
        'index.html', 
        dias=dias_agendamentos, 
        semana_dias=semana_dias, 
        tutores=Tutor.query.all(), 
        animais=Animal.query.all(), 
        vets=Veterinario.query.all(),
        data_selecionada=data_foco.strftime('%Y-%m-%d')
    )

@app.route('/agendar', methods=['POST'])
def agendar():
    try:
        nova_consulta = Consulta(
            tutor_id=int(request.form['tutor_id']),
            animal_id=int(request.form['animal_id']),
            veterinario_id=int(request.form['veterinario_id']),
            data=request.form['data'],
            hora=request.form['hora'],
            tipo=request.form['tipo'],
            sala=request.form['sala'],
            cor_badge=request.form['cor_badge']
        )
        db.session.add(nova_consulta)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro: {e}")
    return redirect(url_for('index'))

@app.route('/deletar_agendamento/<int:id>', methods=['POST'])
def deletar_agendamento(id):
    try:
        agendamento = Consulta.query.get_or_404(id)
        db.session.delete(agendamento)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro: {e}")
    return redirect(request.referrer or url_for('index'))

@app.route('/cadastrar_veterinario', methods=['POST'])
def cadastrar_veterinario():
    try:
        novo_vet = Veterinario(
            nome=request.form['nome'],
            crmv=request.form['crmv'],
            especialidade=request.form.get('especialidade'),
            telefone=request.form.get('telefone'),
            horarios_disponiveis=request.form.get('horarios')
        )
        db.session.add(novo_vet)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro: {e}")
    return redirect(url_for('index'))

@app.route('/editar_veterinario/<int:id>', methods=['POST'])
def editar_veterinario(id):
    try:
        vet = Veterinario.query.get_or_404(id)
        vet.nome = request.form['nome']
        vet.crmv = request.form['crmv']
        vet.especialidade = request.form.get('especialidade')
        vet.telefone = request.form.get('telefone')
        vet.horarios_disponiveis = request.form.get('horarios')
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro: {e}")
    return redirect(url_for('index'))

@app.route('/deletar_veterinario/<int:id>', methods=['POST'])
def deletar_veterinario(id):
    try:
        vet = Veterinario.query.get_or_404(id)
        db.session.delete(vet)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro: {e}")
    return redirect(request.referrer or url_for('index'))

@app.route('/cadastrar_tutor', methods=['POST'])
def cadastrar_tutor():
    try:
        novo_tutor = Tutor(
            nome=request.form['nome'],
            cpf=request.form['cpf'],
            telefone=request.form.get('telefone'),
            email=request.form.get('email'),
            endereco=request.form.get('endereco')
        )
        db.session.add(novo_tutor)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro: {e}")
    return redirect(url_for('index'))

@app.route('/deletar_tutor/<int:id>', methods=['POST'])
def deletar_tutor(id):
    try:
        tutor = Tutor.query.get_or_404(id)
        db.session.delete(tutor)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro: {e}")
    return redirect(request.referrer or url_for('index'))

@app.route('/cadastrar_animal', methods=['POST'])
def cadastrar_animal():
    try:
        novo_animal = Animal(
            nome=request.form['nome'],
            especie=request.form['especie'],
            raca=request.form.get('raca'),    
            idade=request.form.get('idade'),  
            peso=request.form.get('peso'),    
            sexo=request.form.get('sexo'),    
            tutor_id=int(request.form['tutor_id'])
        )
        db.session.add(novo_animal)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro: {e}")
    return redirect(url_for('index'))

@app.route('/deletar_animal/<int:id>', methods=['POST'])
def deletar_animal(id):
    try:
        animal = Animal.query.get_or_404(id)
        db.session.delete(animal)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Erro: {e}")
    return redirect(request.referrer or url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)