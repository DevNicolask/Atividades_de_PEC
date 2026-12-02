
"""
Projeto 07 - Mensagens Secretas

Desafio: Modifique o programa de criptografia para que o usuário
possa informar sua própria chave secreta.
"""

def criptografar_caractere(letra, chave):

    alfabeto = "abcdefghijklmnopqrstuvwxyz"

    posicao = alfabeto.find(letra)

    if posicao == -1:
        return letra

    nova_posicao = (posicao + chave) % 26

    letra_criptografada = alfabeto[nova_posicao]

    return letra_criptografada


def main():

    letra = input().lower()
    chave = int(input())

    resultado = criptografar_caractere(letra, chave)

    print(resultado)


if __name__ == '__main__':
    main()
