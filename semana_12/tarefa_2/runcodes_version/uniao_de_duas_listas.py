"""
Faça um programa que leia duas listas de 10 elementos. Crie uma lista que seja a união entre as 2 listas anteriores, ou seja, que contém os números das duas listas. Não deve conter números repetidos.
"""

def unir_listas(lista_a, lista_b):

    lista_uniao = []

    # Adição dos elementos da primeira lista
    for elemento in lista_a:
        if elemento not in lista_uniao:
            lista_uniao.append(elemento)

    # Adição dos elementos da segunda lista
    for elemento in lista_b:
        if elemento not in lista_uniao:
            lista_uniao.append(elemento)

    return lista_uniao


def main():

    lista_a = []
    lista_b = []

    # Leitura dos elementos da lista A
    for indice in range(10):
        numero = int(input())
        lista_a.append(numero)

    # Leitura dos elementos da lista B
    for indice in range(10):
        numero = int(input())
        lista_b.append(numero)

    # União das listas
    lista_uniao = unir_listas(lista_a, lista_b)

    # Exibição dos resultados
    print(lista_uniao)


if __name__ == '__main__':
    main()