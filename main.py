from flask import Flask, request

app = Flask(__name__)

@app.route('/login', methods=['GET'])
def rota_login():
    nome = request.args.get('nome')
    idade = request.args.get('idade')

    if not nome or not idade:
        return 'Por favor, forneça nome e idade na URL. Exemplo: /login?nome=João&idade=30'

    informacao = f"Bem-vindo {nome}, {idade} anos, ao sistema."
    return informacao

if __name__ == '__main__':
    app.run(debug=True)
