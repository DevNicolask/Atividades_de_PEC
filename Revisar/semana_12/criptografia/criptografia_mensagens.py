"""
Projeto 07 - Mensagens Secretas

Desafio: Criar um programa capaz de criptografar e descriptografar
mensagens inteiras utilizando a cifra de César.
"""


def criptografar_mensagem(mensagem, chave):
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    mensagem_criptografada = ""

    for caractere in mensagem:
        if caractere in alfabeto:
            posicao = alfabeto.find(caractere)
            nova_posicao = (posicao + chave) % 26
            mensagem_criptografada += alfabeto[nova_posicao]
        else:
            mensagem_criptografada += caractere

    return mensagem_criptografada


def descriptografar_mensagem(mensagem, chave):
    mensagem_original = criptografar_mensagem(mensagem, -chave)

    return mensagem_original


def main():

    mensagem = input().lower()
    chave = int(input())

    mensagem_criptografada = criptografar_mensagem(mensagem, chave)

    mensagem_descriptografada = descriptografar_mensagem(mensagem_criptografada, chave)

    # Exibição dos resultados
    print(f"A mensagem criptografada é: {mensagem_criptografada}\n")
    print(f"A mensagem descriptografada é: {mensagem_descriptografada}")


if __name__ == '__main__':
    main()
