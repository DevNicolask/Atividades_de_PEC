"""
Escreva um programa que leia 5 números inteiros e escreva o maior e o menor
deles. Considere que todos os valores são diferentes. Não use as funções
min() e max().
"""

def encontrar_maior_e_menor(lista_numeros):
    # Inicializa ambos com o primeiro elemento da lista como referência
    maior_numero = lista_numeros[0]
    menor_numero = lista_numeros[0]

    # Percorre a lista atualizando o maior e o menor valor encontrado
    for numero in lista_numeros:
        if numero > maior_numero:
            maior_numero = numero

        if numero < menor_numero:
            menor_numero = numero

    return maior_numero, menor_numero


def main():
    lista_numeros = []

    # Entrada de 5 números inteiros pelo usuário
    print("--- Digite 5 números inteiros diferentes ---")
    for indice in range(5):
        numero_digitado = int(input(f"Digite o {indice + 1}º número: "))
        lista_numeros.append(numero_digitado)

    # Processamento para identificar os extremos
    maior_numero, menor_numero = encontrar_maior_e_menor(lista_numeros)

    # Exibição dos resultados
    print("\n--- Resultado ---")
    print(f"Maior número: {maior_numero}")
    print(f"Menor número: {menor_numero}")


if __name__ == '__main__':
    main()