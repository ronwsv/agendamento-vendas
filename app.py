from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/pre-cadastro')
def pre_cadastro():
    return render_template('pre-cadastro.html')

@app.route('/planos')
def planos():
    return render_template('planos.html')

if __name__ == '__main__':
    app.run(debug=True)
