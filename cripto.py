"""
Parte de criptografia do cofre: deriva a chave a partir da senha mestra e faz
o cifra/decifra. Separei do cofre.py pra deixar essa parte mais delicada num
lugar só, longe da bagunça de ler e escrever arquivo.
"""

import base64
import hashlib

from cryptography.fernet import Fernet

ITERACOES = 200000


def deriva_chave(senha_mestra, salt):
    # PBKDF2 pra transformar a senha mestra numa chave que o Fernet aceita. O
    # salt é pra duas senhas mestras iguais não gerarem o mesmo arquivo.
    bruto = hashlib.pbkdf2_hmac("sha256", senha_mestra.encode(), salt, ITERACOES)
    return base64.urlsafe_b64encode(bruto)


def cifra(chave, texto):
    return Fernet(chave).encrypt(texto.encode())


def decifra(chave, token):
    return Fernet(chave).decrypt(token).decode()
