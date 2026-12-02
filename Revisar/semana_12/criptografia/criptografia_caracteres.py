
"""
Projeto 07 - Mensagens Secretas

Desafio: Criptografar caracteres utilizando uma chave secreta
e descriptografar mensagens utilizando uma chave negativa.
"""

def criptografar_caractere(letra, chave):

    alfabeto = "abcdefghijklmnopqrstuvwxyz"

    posicao = alfabeto.find(letra)

    if posicao == -1:
        return letra

    nova_posicao = (posicao + chave) % 26

    return alfabeto[nova_posicao]


def main():

    # Criptografia dos caracteres solicitados
    letra_d = criptografar_caractere('d', 7)
    letra_x = criptografar_caractere('x', 4)

    # Descriptografia da mensagem
    mensagem = "omqemd"
    chave = -12

    mensagem_original = ""

    for caractere in mensagem:
        mensagem_original += criptografar_caractere(caractere, chave)

    # Exibição dos resultados
    print(letra_d)
    print(letra_x)
    print(mensagem_original)


if __name__ == '__main__':
    main()
