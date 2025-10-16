from funçoes import carregar_contatos, adicionar_contatos, deletar_contatos
from flask import Flask, render_template, request


app = Flask(__name__)
contatos = carregar_contatos()

@app.route('/')
def index():
    return render_template('index.html', contatos=contatos)

@app.route('/adicionar', methods=['POST'])
def adicionar():
    nome = request.form.get('nome')
    telefone = request.form.get('telefone')
    if nome and telefone:
        adicionar_contatos(contatos, nome, telefone)
        mensagem = f"Contato {nome} adicionado com sucesso!"
        classe_mensagem = "mensagem-sucesso"
    else:
        mensagem = "Erro ao adicionar contato."
        classe_mensagem = "mensagem-erro"
    return render_template('index.html', contatos=contatos, mensagem=mensagem, classe_mensagem=classe_mensagem)
@app.route('/deletar', methods=['POST'])
def deletar():
    nome = request.form.get('nome')
    if nome:
        deletar_contatos(contatos, nome)
        mensagem = f"Contato {nome} deletado com sucesso!"
    return render_template('index.html', contatos=contatos, mensagem = 'Contato deletado com sucesso!')

if __name__ == "__main__":
    app.run(debug=True)
