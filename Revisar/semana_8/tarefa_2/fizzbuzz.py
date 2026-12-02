"""
Escreva um programa que leia um número inteiro positivo e escreva na tela:

FIZZ se o número é divisível por três;

BUZZ se o número é divisível por cinco;

FIZZBUZZ se o número é divisível por três e por cinco ao mesmo tempo;

O próprio número caso não seja divisível por três ou por cinco.

Para cada número lido apenas uma resposta deve ser impressa.
"""

def classificar_fizzbuzz(numero_inteiro):
    # Verifica primeiro a divisibilidade simultânea por 3 e 5 para evitar retorno antecipado
    if numero_inteiro % 3 == 0 and numero_inteiro % 5 == 0:
        return "FIZZBUZZ"
    elif numero_inteiro % 3 == 0:
        return "FIZZ"
    elif numero_inteiro % 5 == 0:
        return "BUZZ"
    else:
        return numero_inteiro


def main():
    # Entrada do número inteiro positivo
    print("--- Verificador FizzBuzz ---")
    numero_digitado = int(input("Digite um número inteiro positivo: "))

    # Processa a regra de divisibilidade
    resultado = classificar_fizzbuzz(numero_digitado)

    # Exibe a saída correspondente
    print(f"\nResultado: {resultado}")


if __name__ == '__main__':
    main()