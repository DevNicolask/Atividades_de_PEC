"""
Escreva um programa que leia uma lista com 20 números inteiros. Escreva os elementos da lista eliminando elementos repetidos.
"""

def eliminar_repetidos(lista):

    lista_sem_repetidos = []

    for elemento in lista:
        if elemento not in lista_sem_repetidos:
            lista_sem_repetidos.append(elemento)

    return lista_sem_repetidos


def main():

    lista = []

    # Leitura dos elementos da lista
    for _ in range(20):
        numero = int(input())
        lista.append(numero)

    # Eliminação dos elementos repetidos
    lista_sem_repetidos = eliminar_repetidos(lista)

    # Exibição dos resultados
    print(lista_sem_repetidos)


if __name__ == '__main__':
    main()