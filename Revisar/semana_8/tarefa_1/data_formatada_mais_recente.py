"""
Escreva um programa que leia 2 datas (cada data é composta por 3 variáveis
inteiras: dia, mês e ano) e escreva qual delas é a mais recente.
"""

def verificar_data_mais_recente(dia_1, mes_1, ano_1, dia_2, mes_2, ano_2):
    # Compara as tuplas na ordem (ano, mês, dia) para determinar a mais recente
    if (ano_1, mes_1, dia_1) > (ano_2, mes_2, dia_2):
        return 1
    else:
        return 2


def main():
    # Entrada de dados da primeira data
    print("--- Digite os dados da primeira data ---")
    dia_1 = int(input("Dia: "))
    mes_1 = int(input("Mês: "))
    ano_1 = int(input("Ano: "))

    # Entrada de dados da segunda data
    print("\n--- Digite os dados da segunda data ---")
    dia_2 = int(input("Dia: "))
    mes_2 = int(input("Mês: "))
    ano_2 = int(input("Ano: "))

    # Chama a função para identificar qual data é a mais recente
    resultado = verificar_data_mais_recente(dia_1, mes_1, ano_1, dia_2, mes_2, ano_2)

    # Exibe a data mais recente formatada
    print("\nResultado:")
    if resultado == 1:
        print(f"A data mais recente é: {dia_1}/{mes_1}/{ano_1}")
    else:
        print(f"A data mais recente é: {dia_2}/{mes_2}/{ano_2}")


if __name__ == '__main__':
    main()