import os
from flask_mail import Mail, Message
from flask import Flask

app = Flask(__name__)
app.secret_key = 'menuly-secret-key'

# Configuração do Flask-Mail
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'menulybusiness@gmail.com'
app.config['MAIL_PASSWORD'] = 'tpnoprhrpqlozwtz'
app.config['MAIL_DEFAULT_SENDER'] = 'menulybusiness@gmail.com'
mail = Mail(app)

def enviar_email_teste(destinatario, nome):
    try:
        msg = Message('Teste de envio Menuly', recipients=[destinatario])
        msg.body = f'Olá {nome},\n\nEste é um teste de envio de email pelo Flask-Mail.\nEquipe Menuly.'
        mail.send(msg)
        print('Email enviado com sucesso!')
    except Exception as e:
        print('Erro ao enviar email:', e)

if __name__ == '__main__':
    destinatario = input('Digite o email de destino: ')
    nome = input('Digite o nome do destinatário: ')
    enviar_email_teste(destinatario, nome)
