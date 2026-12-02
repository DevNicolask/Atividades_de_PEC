
"""
Projeto 07 - Mensagens Secretas

Desafio: Melhorar a cifra utilizando um alfabeto embaralhado,
incrementando a chave a cada letra e removendo espaços e outros caracteres.
"""

def criptografar_mensagem(mensagem, chave):

    alfabeto = "qwertyuiopasdfghjklzxcvbnm"
    mensagem_criptografada = ""

    for caractere in mensagem.lower():

        if caractere in alfabeto:

            posicao = alfabeto.find(caractere)

            nova_posicao = (posicao + chave) % 26

            mensagem_criptografada += alfabeto[nova_posicao]

            chave += 1

    return mensagem_criptografada


def descriptografar_mensagem(mensagem, chave):

    alfabeto = "qwertyuiopasdfghjklzxcvbnm"
    mensagem_original = ""

    for caractere in mensagem.lower():

        if caractere in alfabeto:

            posicao = alfabeto.find(caractere)

            nova_posicao = (posicao - chave) % 26

            mensagem_original += alfabeto[nova_posicao]

            chave += 1

    return mensagem_original


def main():

    mensagem = input()
    chave = int(input())

    mensagem_criptografada = criptografar_mensagem(mensagem, chave)

    mensagem_descriptografada = descriptografar_mensagem(
        mensagem_criptografada,
        chave
    )

    # Exibição dos resultados
    print(mensagem_criptografada)
    print(mensagem_descriptografada)


if __name__ == '__main__':
    main()