import json

contatos = {}
ARQUIVO = 'contatos.json'
def carregar_contatos():
    try:
        with open("contatos.json","r") as f:
            return json.load(f)
    except FileNotFoundError:
        return  {}

def salvar_contatos(contatos):
    with open(ARQUIVO, 'w') as f:
        json.dump(contatos, f, indent=4)

def adicionar_contatos(contatos, nome, telefone):
    contatos[nome] = telefone
    salvar_contatos(contatos)

def listar_contatos(contatos):
    return contatos

def buscar_contatos(contatos, nome):
    return contatos.get(nome, None)

def deletar_contatos(contatos, nome):
        if nome in contatos:
            del contatos[nome]
            salvar_contatos(contatos)
            return True
        return False
        