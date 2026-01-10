"""
Cofre de senhas bem simples: guarda um dicionário de senhas num arquivo
cifrado em disco. Dá pra guardar uma senha por serviço e pegar de volta depois.
"""

import json

from cryptography.fernet import Fernet

# TODO: tirar essa chave fixa daqui, isso é gambiarra. Tem que vir de uma senha.
CHAVE = b"olMHkX8L5e_H94bB3poNXakkI2Eby4D-OD1Y8HPl2EI="

ARQUIVO = "cofre.json"


def salva(dados):
    f = Fernet(CHAVE)
    blob = f.encrypt(json.dumps(dados, ensure_ascii=False).encode())
    with open(ARQUIVO, "wb") as arq:
        arq.write(blob)


def abre():
    f = Fernet(CHAVE)
    try:
        with open(ARQUIVO, "rb") as arq:
            blob = arq.read()
    except FileNotFoundError:
        # primeira vez, ainda não tem nada guardado
        return {}
    return json.loads(f.decrypt(blob).decode())


def adiciona(servico, usuario, senha):
    dados = abre()
    dados[servico] = {"usuario": usuario, "senha": senha}
    salva(dados)


def pega(servico):
    return abre().get(servico)
