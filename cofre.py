"""
Cofre de senhas bem simples: guarda um dicionário de senhas num arquivo
cifrado em disco. Por enquanto só sei encriptar e decriptar o arquivo inteiro.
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
    with open(ARQUIVO, "rb") as arq:
        blob = arq.read()
    return json.loads(f.decrypt(blob).decode())
