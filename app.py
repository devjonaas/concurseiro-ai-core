from flask import Flask, render_template, request, redirect, url_for
from models import Usuario
from database import salvar_dados, carregar_dados

app = Flask(__name__)


@app.route('/')
def index():
    dados = carregar_dados()
    return render_template('index.html', dados=dados)


@app.route('/login', methods=['POST'])
def login():
    nome = request.form.get('nome')
    cargo = request.form.get('cargo')
    novo_user = Usuario(nome, cargo)
    salvar_dados(novo_user)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
