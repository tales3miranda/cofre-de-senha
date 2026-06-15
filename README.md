# cofre-de-senha

Um cofre de senhas de linha de comando que guarda tudo num arquivo cifrado, trancado por uma **senha mestra**. Sem nuvem, sem conta, sem cadastro — o arquivo é seu e fica na sua máquina.

## Como funciona

Você escolhe uma senha mestra. Dela eu derivo uma chave com **PBKDF2** (SHA-256, 200 mil iterações) usando um salt aleatório de 16 bytes. Essa chave abre e fecha o arquivo com **Fernet**, que por baixo é AES-128 em CBC com HMAC junto — ou seja, além de cifrar, ele garante que ninguém mexeu no arquivo.

O salt fica nos primeiros 16 bytes do arquivo e o resto é o conteúdo cifrado. Como o salt é aleatório e a chave vem da sua senha mestra, sem a senha certa o arquivo não abre. Não tem porta dos fundos.

## Instalação

```
git clone https://github.com/tales3miranda/cofre-de-senha.git
cd cofre-de-senha
pip install -r requirements.txt
```

Precisa de Python 3 e da `cryptography`, que é a única dependência.

## Uso

Gerar uma senha boa:

```
python cli.py gera
```

Guardar uma senha (ele pergunta usuário, senha e a senha mestra; se deixar a senha em branco, eu gero uma):

```
python cli.py adiciona gmail
```

Pegar de volta:

```
python cli.py pega gmail
```

Listar o que tem guardado e remover:

```
python cli.py lista
python cli.py remove gmail
```

A senha e a senha mestra são digitadas sem aparecer na tela. Qualquer comando aceita `-h` se quiser ver a ajuda.

Saída de exemplo:

```
$ python3 cli.py gera
SFJDS5Sr9@s19%vR

$ python3 cli.py adiciona gmail
usuário: tales@exemplo.com
senha (deixa vazio que eu gero): 
senha mestra: 
guardado

$ python3 cli.py lista
senha mestra: 
github
gmail

$ python3 cli.py pega gmail
senha mestra: 
gmail -> tales@exemplo.com / R1urtUDUEO98L*eg
```

(quando roda no terminal, usuário e senhas são digitados sem aparecer na tela — o que aparece aí é só pra mostrar o fluxo)

## Onde fica o cofre

Nasce um arquivo `cofre.json` na pasta onde você rodar (apesar do nome, é binário cifrado, não dá pra ler). Ele está no `.gitignore` justamente pra você não subir suas senhas sem querer. Se quiser guardar em outro lugar, é só mudar o `ARQUIVO` no `cofre.py`.

## Rodando os testes

```
python -m unittest test_cofre -v
```

## Limitações (importante)

- Se você esquecer a senha mestra, era. Não tem recuperação, e isso é de propósito.
- Enquanto o programa roda, a senha mestra passa pela memória. Não é cofre de hardware nem nada blindado.
- Não protege contra máquina já comprometida (keylogger vê você digitando, e acabou).
- É um arquivo só, local. Sem multiusuário, sem sincronizar entre máquinas.
- Fernet usa AES-128. Sobra pra uso pessoal, mas se você precisa de AES-256 por exigência de alguém, não é aqui.
- Cada vez que salva, reescreve o arquivo inteiro. Pra uso pessoal tá ótimo; pra centenas de milhares de entradas, não seria a melhor ideia.

## Por que Fernet e não AES na mão?

Porque AES na mão é tiro no pé. É fácil escolher o modo errado, repetir IV, esquecer a autenticação e nem perceber que deixou tudo vazável. O Fernet já vem com AES-CBC e HMAC amarrados num pacote difícil de usar errado. Pra um cofre pessoal eu prefiro o chato e correto do que o esperto e quebrado.
