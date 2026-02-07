"""
Testes do cofre. Jogo tudo num arquivo temporário pra não encostar no cofre
de verdade da máquina.
"""

import os
import tempfile
import unittest

from cryptography.fernet import InvalidToken

import cofre
import cripto
import senha


class TesteCripto(unittest.TestCase):

    def test_cifra_e_decifra(self):
        salt = b"1234567890123456"
        chave = cripto.deriva_chave("segredo", salt)
        token = cripto.cifra(chave, "oi mundo")
        self.assertEqual(cripto.decifra(chave, token), "oi mundo")

    def test_chave_muda_com_a_senha(self):
        salt = b"1234567890123456"
        a = cripto.deriva_chave("uma", salt)
        b = cripto.deriva_chave("outra", salt)
        self.assertNotEqual(a, b)


class TesteCofre(unittest.TestCase):

    def setUp(self):
        # cada teste num arquivo temporário só dele
        self.pasta = tempfile.mkdtemp()
        cofre.ARQUIVO = os.path.join(self.pasta, "cofre.json")

    def test_guarda_e_pega(self):
        cofre.adiciona("mestra", "gmail", "eu@gmail.com", "s3nh4")
        achado = cofre.pega("mestra", "gmail")
        self.assertEqual(achado["usuario"], "eu@gmail.com")
        self.assertEqual(achado["senha"], "s3nh4")

    def test_lista_em_ordem_e_remove(self):
        cofre.adiciona("mestra", "gmail", "eu", "x")
        cofre.adiciona("mestra", "banco", "eu", "y")
        self.assertEqual(cofre.lista("mestra"), ["banco", "gmail"])
        self.assertTrue(cofre.remove("mestra", "gmail"))
        self.assertEqual(cofre.lista("mestra"), ["banco"])

    def test_senha_mestra_errada_nao_abre(self):
        cofre.adiciona("mestra", "gmail", "eu", "x")
        with self.assertRaises(InvalidToken):
            cofre.pega("errada", "gmail")


class TesteGerador(unittest.TestCase):

    def test_tamanho_certo(self):
        self.assertEqual(len(senha.gera_senha(20)), 20)

    def test_senhas_diferentes(self):
        self.assertNotEqual(senha.gera_senha(), senha.gera_senha())


if __name__ == "__main__":
    unittest.main()
