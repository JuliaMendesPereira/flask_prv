from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return 'bem vindo'


@app.route("/calculadora/soma/<int:n1>/<int:n2>")
def soma(n1,n2):
    return f'resultado {n1+n2}'

@app.route("/calculadora/soma/<int:n1>/<int:n2>")
def subritacao(n1,n2):
    return f'resultado {n1-n2}'

@app.route("/calculadora/soma/<int:n1>/<int:n2>")
def divisao(n1,n2):
    if n2 == 0:
        return f'esta invalido'
    else :
     return f'resultado {n1/n2}'

@app.route("/calculadora/soma/<int:n1>/<int:n2>")
def multiplicacao(n1,n2):
    return f'resultado {n1*n2}'

if __name__ == "__main__":
    app.run(debug=true)