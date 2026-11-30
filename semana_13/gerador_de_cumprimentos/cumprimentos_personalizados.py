"""
Projeto 08 - Gerador de Cumprimentos

Etapa 1: Gerar cumprimentos personalizados combinando adjetivos e hobbies aleatórios.
"""

from random import choice


def gerar_cumprimento(nome, adjetivos, hobbies):

    adjetivo = choice(adjetivos)
    hobby = choice(hobbies)

    cumprimento = f"{nome}, você é {adjetivo} em {hobby}."

    return cumprimento


def main():

    adjetivos = [
        "maravilhoso",
        "acima da média",
        "excelente",
        "incrível",
        "fantástico"
    ]

    hobbies = [
        "andar de bicicleta",
        "programar",
        "fazer chá",
        "praticar esportes",
        "estudar"
    ]

    nome = input()

    resultado = gerar_cumprimento(nome, adjetivos, hobbies)

    print("Gerador de Cumprimentos")
    print("-----------------------")
    print(resultado)
    print("De nada!")


if __name__ == '__main__':
    main()