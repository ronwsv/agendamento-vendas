from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message
from flask_sqlalchemy import SQLAlchemy
import os
import threading

app = Flask(__name__)
app.secret_key = 'menuly-secret-key'

# Configuração do Flask-Mail
app.config['MAIL_SERVER'] = 'smtp.gmail.com'  # Altere para seu servidor SMTP
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'menulybusiness@gmail.com'  # Altere para seu email
app.config['MAIL_PASSWORD'] = 'tpnoprhrpqlozwtz'     # Altere para sua senha de app
app.config['MAIL_DEFAULT_SENDER'] = 'menulybusiness@gmail.com'  # Altere para seu email
mail = Mail(app)

# Configuração do banco de dados SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cadastros.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Modelo de cadastro
class Cadastro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    whatsapp = db.Column(db.String(40), nullable=False)
    negocio = db.Column(db.String(80), nullable=False)

@app.route('/')
def index():
    return render_template('index.html')


# Rota GET exibe formulário, POST processa e envia email
@app.route('/pre-cadastro', methods=['GET', 'POST'])
def pre_cadastro():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        whatsapp = request.form.get('whatsapp')
        negocio = request.form.get('negocio')
        # Salvar no banco
        cadastro = Cadastro(nome=nome, email=email, whatsapp=whatsapp, negocio=negocio)
        db.session.add(cadastro)
        db.session.commit()
        def enviar_emails_background(nome, email, whatsapp, negocio):
            with app.app_context():
                try:
                    # Email para o usuário
                    msg = Message('Seu brinde Menuly: Guia de Dicas', recipients=[email])
                    msg.html = f'''
                        <div style="font-family: Arial, sans-serif; color: #222; max-width: 600px;">
                            <h2 style="color: #1e88e5;">Olá, {nome}!</h2>
                            <p>Obrigado por se cadastrar na <b>Menuly</b>! Em anexo está seu brinde exclusivo:<br>
                            <b>Guia de Dicas Menuly</b>.</p>
                            <p>Aproveite o material e conte com a gente para impulsionar seu negócio!</p>
                            <br>
                            <div style="border-top:1px solid #eee; margin-top:30px; padding-top:20px;">
                                <img src=\"cid:menulylogo\" alt=\"Menuly Logo\" style=\"height:50px;\"><br>
                                <span style=\"font-size:13px; color:#888;\">Equipe Menuly<br>menuly.com.br</span>
                            </div>
                        </div>
                    '''
                    msg.body = f"""Olá {nome},\n\nObrigado por se cadastrar na Menuly! Em anexo está seu brinde: Guia de Dicas Menuly.\nAproveite o material!\nEquipe Menuly - menuly.com.br"""
                    pdf_path = os.path.join(app.root_path, 'Menuly-dicas.pdf')
                    with open(pdf_path, 'rb') as fp:
                        msg.attach('Menuly-dicas.pdf', 'application/pdf', fp.read())
                    logo_path = os.path.join(app.root_path, 'static', 'images', 'menuly-logo.png')
                    if os.path.exists(logo_path):
                        with open(logo_path, 'rb') as img:
                            msg.attach('menuly-logo.png', 'image/png', img.read(), 'inline', headers={"Content-ID": "<menulylogo>"})
                    mail.send(msg)
                    # Email para admin
                    admin_msg = Message('Novo cadastro Menuly', recipients=[app.config['MAIL_USERNAME']])
                    admin_msg.body = f'Novo cadastro:\nNome: {nome}\nEmail: {email}\nWhatsApp: {whatsapp}\nNegócio: {negocio}'
                    mail.send(admin_msg)
                except Exception as e:
                    print('Erro ao enviar email:', e)

        # dispara thread para envio de email em background
        threading.Thread(target=enviar_emails_background, args=(nome, email, whatsapp, negocio)).start()
        flash('Cadastro realizado com sucesso! Confira seu email para receber o brinde.', 'success')
        return redirect(url_for('pre_cadastro'))
    return render_template('pre-cadastro.html')

@app.route('/planos')
def planos():    return render_template('planos.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0')
