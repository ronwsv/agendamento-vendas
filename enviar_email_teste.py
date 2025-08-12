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
app.config['MAIL_PASSWORD'] = 'tpno prhrpqlozwtz'
app.config['MAIL_DEFAULT_SENDER'] = 'menulybusiness@gmail.com'
mail = Mail(app)

def enviar_email_teste(destinatario, nome):
    try:
        with app.app_context():
            msg = Message('Seu brinde Menuly: Guia de Dicas', recipients=[destinatario])
            # Corpo HTML do email
            msg.html = f'''
                <div style="font-family: Arial, sans-serif; color: #222; max-width: 600px;">
                    <h2 style="color: #1e88e5;">Olá, {nome}!</h2>
                    <p>Obrigado por se cadastrar na <b>Menuly</b>! Em anexo está seu brinde exclusivo:<br>
                    <b>Guia de Dicas Menuly</b>.</p>
                    <p>Aproveite o material e conte com a gente para impulsionar seu negócio!</p>
                    <br>
                    <div style="border-top:1px solid #eee; margin-top:30px; padding-top:20px;">
                        <img src="cid:menulylogo" alt="Menuly Logo" style="height:50px;"><br>
                        <span style="font-size:13px; color:#888;">Equipe Menuly<br>menuly.com.br</span>
                    </div>
                </div>
            '''
            # Corpo texto simples (fallback)
            msg.body = f"""Olá {nome},\n\nObrigado por se cadastrar na Menuly! Em anexo está seu brinde: Guia de Dicas Menuly.\nAproveite o material!\nEquipe Menuly - menuly.com.br"""
            # Anexar PDF
            pdf_path = os.path.join(os.path.dirname(__file__), 'Menuly-dicas.pdf')
            with open(pdf_path, 'rb') as fp:
                msg.attach('Menuly-dicas.pdf', 'application/pdf', fp.read())
            # Anexar logo como imagem inline
            logo_path = os.path.join(os.path.dirname(__file__), 'static', 'images', 'menuly-logo.png')
            if os.path.exists(logo_path):
                with open(logo_path, 'rb') as img:
                    msg.attach('menuly-logo.png', 'image/png', img.read(), 'inline', headers=[['Content-ID', '<menulylogo>']])
            mail.send(msg)
            print('Email enviado com sucesso!')
    except Exception as e:
        print('Erro ao enviar email:', e)

if __name__ == '__main__':
    destinatario = input('Digite o email de destino: ')
    nome = input('Digite o nome do destinatário: ')
    enviar_email_teste(destinatario, nome)
