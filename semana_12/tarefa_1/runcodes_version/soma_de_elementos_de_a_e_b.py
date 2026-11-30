"""
Dadas duas listas A e B contendo 20 elementos inteiros cada, gerar e exibir uma lista C do mesmo tamanho cujos elementos sejam a soma dos respectivos elementos de A e B.
"""

def somar_listas(lista_a, lista_b):

    lista_c = []

    for indice in range(20):
        soma_dos_elementos = lista_a[indice] + lista_b[indice]
        lista_c.append(soma_dos_elementos)

    return lista_c


def main():

    lista_a = []
    lista_b = []

    # Leitura dos elementos da lista A
    for indice in range(20):
        elemento = int(input())
        lista_a.append(elemento)

    # Leitura dos elementos da lista B
    for indice in range(20):
        elemento = int(input())
        lista_b.append(elemento)

    # Processamento e exibição da lista C
    lista_c = somar_listas(lista_a, lista_b)

    print(lista_a)
    print(lista_b)
    print(lista_c)


if __name__ == '__main__':
    main(