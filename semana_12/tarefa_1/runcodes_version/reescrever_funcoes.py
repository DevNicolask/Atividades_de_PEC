"""
As estruturas básicas de programação são sequência, condição e repetição. Usando apenas as estruturas básicas de programação, reescreva as funções abaixo (sem utilizá-las):

a) len(), que recebe uma lista e retorna número de itens;
b) reverse(), que recebe uma lista e retorna uma lista com os itens na ordem invertida;
c) min(), que recebe uma lista e retorna o menor valor;
d) max(), que recebe uma lista e retorna o maior valor;
e) sum(), que recebe uma lista e retorna a soma dos valores.

Faça a leitura dos valores necessários pelo teclado, a leitura de um número 0 (zero) encerra a leitura dos elementos da lista. Para cada uma das opções, imprima a lista que foi lida e o resultado encontrado.
"""

def comprimento(lista):

    quantidade_de_itens = 0

    for _ in lista:
        quantidade_de_itens += 1

    return quantidade_de_itens


def inverter(lista):

    lista_invertida = []
    indice = comprimento(lista) - 1

    while indice >= 0:
        lista_invertida.append(lista[indice])
        indice -= 1

    return lista_invertida


def minimo(lista):

    menor_valor = lista[0]

    for elemento in lista:
        if elemento < menor_valor:
            menor_valor = elemento

    return menor_valor


def maximo(lista):

    maior_valor = lista[0]

    for elemento in lista:
        if elemento > maior_valor:
            maior_valor = elemento

    return maior_valor


def soma(lista):

    soma_dos_valores = 0

    for elemento in lista:
        soma_dos_valores += elemento

    return soma_dos_valores


def main():

    lista = []

    while True:
        valor = int(input())

        if valor == 0:
            break

        lista.append(valor)

    print(lista)
    print(comprimento(lista))
    print(inverter(lista))
    print(minimo(lista))
    print(maximo(lista))
    print(soma(lista))


if __name__ == '__main__':
    main()