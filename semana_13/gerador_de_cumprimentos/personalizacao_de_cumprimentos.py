
"""
Projeto 08 - Gerador de Cumprimentos

Etapa 3: Permitir personalizar a lista de hobbies, adicionando, removendo e exibindo itens.
Também impedir hobbies duplicados e remoções de itens inexistentes.
"""

from random import choice


def gerar_cumprimento(nome, adjetivos, hobbies):

    adjetivo = choice(adjetivos)
    hobby = choice(hobbies)

    return f"{nome}, você é {adjetivo} em {hobby}."


def adicionar_hobby(hobbies, novo_hobby):

    if novo_hobby not in hobbies:
        hobbies.append(novo_hobby)
        return True

    return False


def remover_hobby(hobbies, hobby_removido):

    if hobby_removido in hobbies:
        hobbies.remove(hobby_removido)
        return True

    return False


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
        print("a = adicionar hobby")
        print("d = remover hobby")
        print("p = imprimir hobbies")
        print("q = sair")

        opcao = input().lower()

        if opcao == 'c':

            resultado = gerar_cumprimento(nome, adjetivos, hobbies)

            print(resultado)
            print("De nada!")

        elif opcao == 'a':

            novo_hobby = input()

            if adicionar_hobby(hobbies, novo_hobby):
                print("Hobby adicionado com sucesso!")
            else:
                print("Esse hobby já está na lista!")

        elif opcao == 'd':

            hobby_removido = input()

            if remover_hobby(hobbies, hobby_removido):
                print("Hobby removido com sucesso!")
            else:
                print("O hobby não está na lista!")

        elif opcao == 'p':

            print(hobbies)

        elif opcao == 'q':

            executar = False

        else:

            print("Insira uma opção válida!")


if __name__ == '__main__':
    main()
