
"""
Projeto 07 - Mensagens Secretas

Desafio: Calculadora do amor.

Percorrer os caracteres dos dois nomes e calcular um placar
de compatibilidade com base nas vogais e nas letras da palavra "amor".
"""

def calcular_compatibilidade(nome_1, nome_2):

    placar = 0

    nomes = nome_1.lower() + nome_2.lower()

    for caractere in nomes:

        if caractere in "aeiou":
            placar += 5

        if caractere in "amor":
            placar += 10

    return placar


def classificar_compatibilidade(placar):

    if placar < 10:
        return "Esqueça esta pessoa! Nunca vai dar certo!"

    elif placar < 30:
        return "Vocês podem ser bons amigos!"

    elif placar < 50:
        return "Existe uma boa compatibilidade!"

    elif placar < 80:
        return "Vocês têm uma ótima conexão!"

    else:
        return "Vocês têm um relacionamento incrível, essa é pra casar!"


def main():

    nome_1 = input()
    nome_2 = input()

    placar = calcular_compatibilidade(nome_1, nome_2)

    resultado = classificar_compatibilidade(placar)

    # Exibição dos resultados
    print(placar)
    print(resultado)


if __name__ == '__main__':
    main()
