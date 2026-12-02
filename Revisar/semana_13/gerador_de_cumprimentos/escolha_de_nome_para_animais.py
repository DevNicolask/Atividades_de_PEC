
"""
Projeto 08 - Gerador de Cumprimentos

Desafio: Serviço de escolha de nome para animais de estimação.

Criar um programa que ajude o usuário a escolher nomes para seus animais,
permitindo adicionar, remover e listar nomes disponíveis.
"""

from random import choice


def selecionar_lista(categoria, nomes_machos, nomes_femeas):

    if categoria == 'm':
        return nomes_machos
    elif categoria == 'f':
        return nomes_femeas

    return None


def gerar_nomes(lista_nomes, quantidade):

    nomes_escolhidos = []

    for _ in range(quantidade):
        nome = choice(lista_nomes)
        nomes_escolhidos.append(nome)

    return nomes_escolhidos


def adicionar_nome(lista_nomes, novo_nome):

    if novo_nome not in lista_nomes:
        lista_nomes.append(novo_nome)
        return True

    return False


def remover_nome(lista_nomes, nome_removido):

    if nome_removido in lista_nomes:
        lista_nomes.remove(nome_removido)
        return True

    return False


def main():

    executar = True

    nomes_machos = [
        "Martin",
        "Thor",
        "Max",
        "Bob",
        "Rex"
    ]

    nomes_femeas = [
        "Luna",
        "Mel",
        "Bella",
        "Nina",
        "Lola"
    ]

    while executar:

        print("Serviço de escolha de nome para animais")
        print("1 - Escolher nomes")
        print("2 - Adicionar nome")
        print("3 - Remover nome")
        print("4 - Listar nomes")
        print("0 - Sair")

        opcao = input()

        if opcao == '1':

            categoria = input()

            lista_nomes = selecionar_lista(
                categoria,
                nomes_machos,
                nomes_femeas
            )

            if lista_nomes is not None:

                quantidade = int(input())

                nomes_escolhidos = gerar_nomes(
                    lista_nomes,
                    quantidade
                )

                for nome in nomes_escolhidos:
                    print(f"Você deve chamar seu animal de estimação de {nome}")

            else:

                print("Categoria inválida!")

        elif opcao == '2':

            categoria = input()

            lista_nomes = selecionar_lista(
                categoria,
                nomes_machos,
                nomes_femeas
            )

            if lista_nomes is not None:

                novo_nome = input()

                if adicionar_nome(lista_nomes, novo_nome):
                    print("Nome adicionado com sucesso!")
                else:
                    print("Esse nome já está cadastrado!")

            else:

                print("Categoria inválida!")

        elif opcao == '3':

            categoria = input()

            lista_nomes = selecionar_lista(
                categoria,
                nomes_machos,
                nomes_femeas
            )

            if lista_nomes is not None:

                nome_removido = input()

                if remover_nome(lista_nomes, nome_removido):
                    print("Nome removido com sucesso!")
                else:
                    print("Esse nome não está cadastrado!")

            else:

                print("Categoria inválida!")

        elif opcao == '4':

            print("Nomes masculinos:", nomes_machos)
            print("Nomes femininos:", nomes_femeas)

        elif opcao == '0':

            executar = False

        else:

            print("Opção inválida!")


if __name__ == '__main__':
    main()