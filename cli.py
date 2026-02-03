"""
Linha de comando do cofre.

Exemplos:
    python cli.py adiciona gmail
    python cli.py pega gmail
    python cli.py lista
    python cli.py gera
"""

import argparse
from getpass import getpass

from cryptography.fernet import InvalidToken

import cofre
import senha


def montar_argumentos():
    parser = argparse.ArgumentParser(description="Cofre de senhas trancado por uma senha mestra.")
    parser.add_argument("comando", help="adiciona, pega, lista, remove ou gera")
    parser.add_argument("servico", nargs="?", help="nome do serviço (pra adiciona, pega e remove)")
    return parser.parse_args()


def pede_mestra():
    # junto o getpass num lugar só pra não repetir em todo comando
    return getpass("senha mestra: ")


def main():
    args = montar_argumentos()

    # TODO: dava pra aceitar o caminho do cofre por argumento, hoje é sempre cofre.json
    if args.comando in ("adiciona", "pega", "remove") and not args.servico:
        print(f"o comando {args.comando} precisa do nome do serviço")
        return

    try:
        if args.comando == "adiciona":
            usuario = input("usuário: ")
            s = getpass("senha (deixa vazio que eu gero): ") or senha.gera_senha()
            cofre.adiciona(pede_mestra(), args.servico, usuario, s)
            print("guardado")
        elif args.comando == "pega":
            achado = cofre.pega(pede_mestra(), args.servico)
            if achado:
                print(f"{args.servico} -> {achado['usuario']} / {achado['senha']}")
            else:
                print("não achei")
        elif args.comando == "lista":
            for nome in cofre.lista(pede_mestra()):
                print(nome)
        elif args.comando == "remove":
            if cofre.remove(pede_mestra(), args.servico):
                print("removido")
            else:
                print("não achei")
        elif args.comando == "gera":
            print(senha.gera_senha())
        else:
            print(f"não conheço esse comando: {args.comando}")
    except InvalidToken:
        print("senha mestra errada")


if __name__ == "__main__":
    main()
