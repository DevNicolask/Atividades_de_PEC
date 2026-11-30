
"""
Projeto 08 - Gerador de Cumprimentos

Etapa 2: Permitir que o usuário receba vários cumprimentos até decidir sair.
"""

from random import choice


def gerar_cumprimento(nome, adjetivos, hobbies):

    adjetivo = choice(adjetivos)
    hobby = choice(hobbies)

    return f"{nome}, você é {adjetivo} em {hobby}."


def main():

    executar = True

    adjetivos = [
        "maravilhoso",
        "acima da média",
        "excelente"
    ]

    hobbies = [
        "andar de bicicleta",
        "programar",
        "fazer chá"
    ]

    nome = input()

    while executar:

        print("Menu")
        print("c = obter cumprimento")
        print("q = sair")

        opcao = input().lower()

        if opcao == 'c':

            resultado = gerar_cumprimento(nome, adjetivos, hobbies)

            print(resultado)
            print("De nada!")

        elif opcao == 'q':

            executar = False

        else:

            print("Escolha uma opção válida!")


if __name__ == '__main__':
    main()
