"""
Escreva um programa que leia uma lista com 10 números reais, calcule e mostre a lista, a quantidade de números negativos e a soma dos números positivos dessa lista.
"""

def contar_negativos(lista):

    quantidade_de_negativos = 0

    for numero in lista:
        if numero < 0:
            quantidade_de_negativos += 1

    return quantidade_de_negativos


def somar_positivos(lista):

    soma_dos_positivos = 0

    for numero in lista:
        if numero > 0:
            soma_dos_positivos += numero

    return soma_dos_positivos


def main():

    lista = []

    # Leitura dos elementos da lista
    for _ in range(10):
        numero = int(input())
        lista.append(numero)

    # Processamento dos resultados
    quantidade_de_negativos = contar_negativos(lista)
    soma_dos_positivos = somar_positivos(lista)

    # Exibição dos resultados
    print(lista)
    print(quantidade_de_negativos)
    print(soma_dos_positivos)


if __name__ == '__main__':
    main()