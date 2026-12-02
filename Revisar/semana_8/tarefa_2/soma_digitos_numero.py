"""
Escreva um programa que leia um número inteiro. Mostre a soma dos dígitos
para os números entre 0 (zero) e 100 mil ou -1 para outros valores.

Exemplo:
Em 16759 a soma dos dígitos é 1 + 6 + 7 + 5 + 9 = 31.
Em 136759 o valor é maior que 100 mil e deve retornar -1.
Em -100 o valor é negativo e deve retornar -1.
"""

def somar_digitos(numero_inteiro):
    # Retorna -1 caso o número esteja fora do intervalo permitido (entre 0 e 100.000)
    if numero_inteiro < 0 or numero_inteiro > 100000:
        return -1

    soma_digitos = 0

    # Extrai e soma cada dígito da direita para a esquerda usando resto e divisão inteira por 10
    while numero_inteiro > 0:
        soma_digitos += numero_inteiro % 10
        numero_inteiro //= 10

    return soma_digitos


def main():
    # Entrada do número inteiro
    print("--- Somador de Dígitos ---")
    numero_digitado = int(input("Digite um número inteiro (entre 0 e 100.000): "))

    # Calcula a soma dos dígitos ou valida o limite
    resultado = somar_digitos(numero_digitado)

    # Exibe o resultado
    print(f"\nResultado: {resultado}")


if __name__ == '__main__':
    main()