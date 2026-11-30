"""
Escreva um programa que leia dois conjuntos de números reais, armazenando-os em listas e calcule o produto escalar entre eles. Os conjuntos têm 5 elementos cada. Imprimir os dois conjuntos e o produto escalar.
"""

def produto_escalar(lista_x, lista_y):

    produto = 0

    for indice in range(5):
        produto += lista_x[indice] * lista_y[indice]

    return produto


def montar_enunciado(lista_x, lista_y):
    partes = []
    for i in range(len(lista_x)):
        partes.append(f"({lista_x[i]} x {lista_y[i]})")
    
    return " + ".join(partes) + " = "


def main():

    lista_x = []
    lista_y = []

    # Leitura dos elementos da lista X
    for _ in range(5):
        numero = int(input())
        lista_x.append(numero)

    # Leitura dos elementos da lista Y
    for _ in range(5):
        numero = int(input())
        lista_y.append(numero)

    # Enunciado do produto escalar
    enunciado = montar_enunciado(lista_x, lista_y)

    # Cálculo do produto escalar
    resultado = produto_escalar(lista_x, lista_y)

    # Saida de dados
    print(f"{lista_x}\n{lista_y}\n{enunciado}{resultado}")


if __name__ == '__main__':
    main()