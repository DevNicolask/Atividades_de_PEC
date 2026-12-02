
"""
Projeto 08 - Gerador de Cumprimentos

Etapa 1: Criar um programa que gere um cumprimento aleatório para o usuário.
"""

from random import choice


def gerar_cumprimento(cumprimentos):

    cumprimento = choice(cumprimentos)

    return cumprimento


def main():

    cumprimentos = [
        "Excelente trabalho. Realmente muito bem feito.",
        "Suas habilidades de programação são muito boas.",
        "Você é um humano excelente.",
        "Você está fazendo um ótimo trabalho.",
        "Continue assim, seu esforço está valendo a pena."
    ]

    resultado = gerar_cumprimento(cumprimentos)

    print("Gerador de Cumprimentos")
    print("-----------------------")
    print(resultado)
    print("De nada!")


if __name__ == '__main__':
    main()
