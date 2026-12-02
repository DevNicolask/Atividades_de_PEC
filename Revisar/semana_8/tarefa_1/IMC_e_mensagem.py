"""
O índice de massa corporal (IMC) é uma medida internacional usada para
calcular se uma pessoa está no peso ideal. O IMC é determinado pela divisão
da massa do indivíduo pelo quadrado de sua altura, em que a massa está em
quilogramas e a altura em metros. Escreva um programa que leia a massa
(o peso) e a altura de uma pessoa e calcula o IMC de uma pessoa, e depois,
mostra uma das seguintes mensagens:

IMC < 18,5: Abaixo do peso
IMC < 25: Peso normal
IMC < 30: Sobrepeso
IMC < 35: Obeso leve
IMC < 40: Obeso moderado
IMC >= 40: Obeso mórbido
"""

def calcular_imc(peso_kg, altura_m):
    # Calcula o IMC dividindo o peso pelo quadrado da altura
    return peso_kg / (altura_m ** 2)


def obter_classificacao_imc(valor_imc):
    # Retorna a categoria correspondente de acordo com as faixas padrão do IMC
    if valor_imc < 18.5:
        return "Abaixo do peso"
    elif valor_imc < 25:
        return "Peso normal"
    elif valor_imc < 30:
        return "Sobrepeso"
    elif valor_imc < 35:
        return "Obeso leve"
    elif valor_imc < 40:
        return "Obeso moderado"
    else:
        return "Obeso mórbido"


def main():
    # Entrada de dados do usuário
    print("--- Calculadora de Índice de Massa Corporal (IMC) ---")
    peso_kg = float(input("Digite o peso (em kg): "))
    altura_m = float(input("Digite a altura (em metros): "))

    # Processamento do cálculo e classificação
    valor_imc = calcular_imc(peso_kg, altura_m)
    classificacao = obter_classificacao_imc(valor_imc)

    # Exibição dos resultados formatados
    print("\n--- Resultado ---")
    print(f"IMC calculado: {valor_imc:.2f}")
    print(f"Classificação: {classificacao}")


if __name__ == '__main__':
    main()