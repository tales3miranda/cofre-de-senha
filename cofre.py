"""
Cofre de senhas bem simples: guarda um dicionário de senhas num arquivo
cifrado em disco, trancado por uma senha mestra. A parte de criptografia mora
no cripto.py; aqui é só ler/escrever o arquivo e mexer no dicionário.
"""

import json
import os

import cripto

ARQUIVO = "cofre.json"

# TODO: trocar a senha mestra hoje só dá apagando o cofre e criando de novo.


def salva(senha_mestra, dados):
    salt = os.urandom(16)
    chave = cripto.deriva_chave(senha_mestra, salt)
    token = cripto.cifra(chave, json.dumps(dados, ensure_ascii=False))
    with open(ARQUIVO, "wb") as arq:
        arq.write(salt + token)  # salt nos primeiros 16 bytes, o resto é o cifrado


def abre(senha_mestra):
    try:
        with open(ARQUIVO, "rb") as arq:
            conteudo = arq.read()
    except FileNotFoundError:
        # primeira vez, ainda não tem nada guardado
        return {}
    salt, token = conteudo[:16], conteudo[16:]
    chave = cripto.deriva_chave(senha_mestra, salt)
    return json.loads(cripto.decifra(chave, token))


def adiciona(senha_mestra, servico, usuario, senha):
    dados = abre(senha_mestra)
    dados[servico] = {"usuario": usuario, "senha": senha}
    salva(senha_mestra, dados)


def pega(senha_mestra, servico):
    return abre(senha_mestra).get(servico)


def lista(senha_mestra):
    return sorted(abre(senha_mestra).keys())


def remove(senha_mestra, servico):
    dados = abre(senha_mestra)
    if servico not in dados:
        return False
    del dados[servico]
    salva(senha_mestra, dados)
    return True
