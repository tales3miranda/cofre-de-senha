"""
Cofre de senhas bem simples: guarda um dicionário de senhas num arquivo
cifrado em disco, trancado por uma senha mestra. A chave vem da senha mestra,
não fica mais nada secreto dentro do código.
"""

import json
import os
import base64
import hashlib

from cryptography.fernet import Fernet

ARQUIVO = "cofre.json"
ITERACOES = 200000

# TODO: trocar a senha mestra hoje só dá apagando o cofre e criando de novo.


def deriva(senha_mestra, salt):
    # PBKDF2 pra transformar a senha mestra numa chave que o Fernet aceita. O
    # salt é pra duas senhas mestras iguais não gerarem o mesmo arquivo.
    bruto = hashlib.pbkdf2_hmac("sha256", senha_mestra.encode(), salt, ITERACOES)
    return base64.urlsafe_b64encode(bruto)


def salva(senha_mestra, dados):
    salt = os.urandom(16)
    f = Fernet(deriva(senha_mestra, salt))
    blob = f.encrypt(json.dumps(dados, ensure_ascii=False).encode())
    with open(ARQUIVO, "wb") as arq:
        arq.write(salt + blob)  # salt nos primeiros 16 bytes, o resto é o cifrado


def abre(senha_mestra):
    try:
        with open(ARQUIVO, "rb") as arq:
            conteudo = arq.read()
    except FileNotFoundError:
        # primeira vez, ainda não tem nada guardado
        return {}
    salt, blob = conteudo[:16], conteudo[16:]
    f = Fernet(deriva(senha_mestra, salt))
    return json.loads(f.decrypt(blob).decode())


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
