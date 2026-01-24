"""
Gerador de senha. Uso o secrets em vez do random comum porque o random comum é
previsível e não presta pra nada que precise ser secreto.
"""

import secrets
import string

ALFABETO = string.ascii_letters + string.digits + "!@#$%&*-_"


def gera_senha(tamanho=16):
    return "".join(secrets.choice(ALFABETO) for _ in range(tamanho))
