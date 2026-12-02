"""
Escreva um programa que leia, separadamente, dia, mês e ano da data atual.
Leia, da mesma forma, a data de nascimento de uma pessoa, calcule e escreva
a idade exata em anos.
"""

def calcular_idade_exata(dia_atual, mes_atual, ano_atual, dia_nascimento, mes_nascimento, ano_nascimento):
    # Calcula a diferença bruta entre os anos
    idade = ano_atual - ano_nascimento

    # Subtrai 1 ano caso a pessoa ainda não tenha feito aniversário no ano atual
    if (mes_atual, dia_atual) < (mes_nascimento, dia_nascimento):
        idade -= 1

    return idade


def main():
    # Entrada de dados da data atual
    print("--- Digite os dados da data atual ---")
    dia_atual = int(input("Dia atual: "))
    mes_atual = int(input("Mês atual: "))
    ano_atual = int(input("Ano atual: "))

    # Entrada de dados da data de nascimento
    print("\n--- Digite os dados da data de nascimento ---")
    dia_nascimento = int(input("Dia de nascimento: "))
    mes_nascimento = int(input("Mês de nascimento: "))
    ano_nascimento = int(input("Ano de nascimento: "))

    # Calcula a idade exata
    idade_exata = calcular_idade_exata(
        dia_atual, mes_atual, ano_atual,
        dia_nascimento, mes_nascimento, ano_nascimento
    )

    # Exibe o resultado final
    print(f"\nIdade exata: {idade_exata} anos")


if __name__ == '__main__':
    main()