"""
Escreva um programa que leia a altura e o sexo de uma pessoa, considere
1 para 'homens' e 2 para 'mulheres'. Usando duas casas decimais, calcule
e mostre o peso ideal utilizando as seguintes fórmulas:

Para homens: (72.7 * altura) - 58

Para mulheres: (62.1 * altura) - 44.7
"""

def calcular_peso_ideal(altura_m, codigo_sexo):
    # Aplica a fórmula específica correspondente ao sexo informado (1 = Masculino, 2 = Feminino)
    if codigo_sexo == 1:
        return (72.7 * altura_m) - 58
    else:
        return (62.1 * altura_m) - 44.7


def main():
    # Entrada de dados do usuário
    print("--- Calculadora de Peso Ideal ---")
    altura_m = float(input("Digite a altura (em metros): "))
    codigo_sexo = int(input("Digite o sexo (1 para Masculino | 2 para Feminino): "))

    # Calcula o peso ideal com base nos dados fornecidos
    peso_ideal = calcular_peso_ideal(altura_m, codigo_sexo)

    # Exibe o resultado formatado com duas casas decimais
    print("\n--- Resultado ---")
    print(f"Peso ideal: {peso_ideal:.2f} kg")


if __name__ == '__main__':
    main()