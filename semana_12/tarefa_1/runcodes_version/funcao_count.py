
"""
Usando apenas as estruturas básicas de programação, reescreva a função count(), que recebe uma lista e um valor e retorna o número de ocorrências do valor na lista.

Faça a leitura pelo teclado, a leitura de um 0 (zero) encerra a leitura. Primeiro leia a lista e depois o valor para pesquisar. Imprima a lista que foi lida, o valor pesquisado e o resultado encontrado.
"""

def contar(lista, valor):

    quantidade_de_ocorrencias = 0

    for elemento in lista:
        if elemento == valor:
            quantidade_de_ocorrencias += 1

    return quantidade_de_ocorrencias


def main():

    lista = []

    while True:
        numero = int(input())

        if numero == 0:
            break

        lista.append(numero)

    valor_pesquisado = int(input())

    quantidade_de_ocorrencias = contar(lista, valor_pesquisado)

    print(lista)
    print(valor_pesquisado)
    print(quantidade_de_ocorrencias)


if __name__ == '__main__':
    main()
