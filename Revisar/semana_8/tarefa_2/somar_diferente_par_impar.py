"""
Escreva um programa que leia um número inteiro e some 5 caso o valor lido
seja par ou some 8 caso o valor lido seja ímpar. Mostre na tela o resultado
da operação.
"""

def somar_por_paridade(numero_inteiro):
    # Verifica se o número é par (resto da divisão por 2 igual a zero) ou ímpar
    if numero_inteiro % 2 == 0:
        return numero_inteiro + 5
    else:
        return numero_inteiro + 8


def main():
    # Entrada do número inteiro
    print("--- Calculadora por Paridade ---")
    numero_digitado = int(input("Digite um número inteiro: "))

    # Calcula o novo valor de acordo com a paridade do número informado
    resultado = somar_por_paridade(numero_digitado)

    # Exibe o resultado da operação
    print(f"\nResultado: {resultado}")


if __name__ == '__main__':
    main()