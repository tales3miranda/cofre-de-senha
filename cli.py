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

import cofre
import senha


def montar_argumentos():
    parser = argparse.ArgumentParser(description="Cofre de senhas trancado por uma senha mestra.")
    parser.add_argument("comando", help="adiciona, pega, lista, remove ou gera")
    parser.add_argument("servico", nargs="?", help="nome do serviço (pra adiciona, pega e remove)")
    return parser.parse_args()


def main():
    args = montar_argumentos()

    if args.comando == "adiciona":
        usuario = input("usuário: ")
        s = getpass("senha (deixa vazio que eu gero): ") or senha.gera_senha()
        mestra = getpass("senha mestra: ")
        cofre.adiciona(mestra, args.servico, usuario, s)
        print("guardado")
    elif args.comando == "pega":
        mestra = getpass("senha mestra: ")
        achado = cofre.pega(mestra, args.servico)
        if achado:
            print(f"{args.servico} -> {achado['usuario']} / {achado['senha']}")
        else:
            print("não achei")
    elif args.comando == "lista":
        mestra = getpass("senha mestra: ")
        for nome in cofre.lista(mestra):
            print(nome)
    elif args.comando == "remove":
        mestra = getpass("senha mestra: ")
        if cofre.remove(mestra, args.servico):
            print("removido")
        else:
            print("não achei")
    elif args.comando == "gera":
        print(senha.gera_senha())
    else:
        print(f"não conheço esse comando: {args.comando}")


if __name__ == "__main__":
    main()
