"""
Escreva um programa que leia 10 números inteiros e os armazene em uma lista. Imprima a lista, o maior elemento e a posição que ele se encontra.
"""

def maior_elemento(lista):

    maior_valor = lista[0]
    posicao_maior = 0

    for indice in range(10):
        if lista[indice] > maior_valor:
            maior_valor = lista[indice]
            posicao_maior = indice

    return maior_valor, posicao_maior


def main():

    lista = []

    # Leitura dos elementos da lista
    for indice in range(10):
        numero = int(input())
        lista.append(numero)

    # Identificação do maior elemento e sua posição
    maior_valor, posicao_maior = maior_elemento(lista)

    # Exibição dos resultados
    print(lista)
    print(maior_valor)
    print(posicao_maior)


if __name__ == '__main__':
    main()