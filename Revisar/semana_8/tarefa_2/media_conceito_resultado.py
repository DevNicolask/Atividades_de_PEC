"""
Escreva um programa que leia o número de matrícula de um aluno, suas notas
em 3 provas e a média das notas obtidas nos exercícios que fazem parte da
sua avaliação. Calcule a média final usando a fórmula:

Média Final = (Nota 1 + Nota 2 * 2 + Nota 3 * 3 + Média Exercícios) / 7

O programa deve escrever a matrícula do aluno, a média final, o conceito
correspondente e a mensagem "Aprovado" se o conceito for A, B ou C ou
"Reprovado" se o conceito for D ou E.
"""

def calcular_conceito(media_final):
    # Atribui o conceito correspondente de acordo com a faixa da média final
    if media_final >= 9.0:
        return "A"
    elif media_final >= 7.5:
        return "B"
    elif media_final >= 6.0:
        return "C"
    elif media_final >= 4.0:
        return "D"
    else:
        return "E"


def verificar_situacao(conceito):
    # Define aprovação para conceitos A, B ou C e reprovação para D ou E
    if conceito in ("A", "B", "C"):
        return "Aprovado"
    else:
        return "Reprovado"


def main():
    # Entrada de dados do aluno e suas avaliações
    print("--- Sistema de Avaliação Escolar ---")
    matricula = input("Digite a matrícula do aluno: ")
    nota_1 = float(input("Digite a Nota 1: "))
    nota_2 = float(input("Digite a Nota 2: "))
    nota_3 = float(input("Digite a Nota 3: "))
    media_exercicios = float(input("Digite a média dos exercícios: "))

    # Calcula a média final ponderada conforme a fórmula especificada
    media_final = (nota_1 + nota_2 * 2 + nota_3 * 3 + media_exercicios) / 7

    # Obtém o conceito e a situação final do aluno
    conceito = calcular_conceito(media_final)
    situacao = verificar_situacao(conceito)

    # Exibe o boletim formatado
    print("\n--- Boletim do Aluno ---")
    print(f"Matrícula: {matricula}")
    print(f"Média Final: {media_final:.2f}")
    print(f"Conceito: {conceito}")