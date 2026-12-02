"""
Escreva um programa que leia 5 números inteiros, calcule e mostre a média
e escreva os que são maiores que a média. Considere duas casas decimais.
"""

def calcular_media(lista_numeros):
    # Calcula a média aritmética dividindo a soma pela quantidade de elementos
    return sum(lista_numeros) / len(lista_numeros)


def main():
    lista_numeros = []

    # Entrada de 5 números inteiros
    print("--- Digite 5 números inteiros ---")
    for indice in range(5):
        numero_digitado = int(input(f"Digite o {indice + 1}º número: "))
        lista_numeros.append(numero_digitado)

    # Calcula a média dos números informados
    media_calculada = calcular_media(lista_numeros)

    # Exibe a média formatada com duas casas decimais conforme solicitado no enunciado
    print("\n--- Resultado ---")
    print(f"Média: {media_calculada:.2f}")

    # Filtra e exibe apenas os valores estritamente maiores que a média
    print("Números maiores que a média:")
    for numero in lista_numeros:
        if numero > media_calculada:
            print(numero)


if __name__ == '__main__':
    main()