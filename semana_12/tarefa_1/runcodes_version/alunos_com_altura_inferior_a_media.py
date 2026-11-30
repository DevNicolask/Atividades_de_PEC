"""
Foram anotados nomes, idades e alturas de 30 alunos. Faça um programa que determine quais alunos com mais de 13 anos possuem altura inferior à média de altura dos alunos.
"""

def calcular_media(alturas):

    soma_das_alturas = 0

    for altura in alturas:
        soma_das_alturas += altura

    media_de_altura = soma_das_alturas / 30

    return round(media_de_altura, 2)


def alunos_abaixo_da_media(nomes, idades, alturas, media):

    alunos = []

    for indice in range(30):
        if idades[indice] > 13 and alturas[indice] < media:
            alunos.append((nomes[indice], idades[indice], alturas[indice]))

    return alunos


def main():

    nomes = []
    idades = []
    alturas = []

    # Leitura dos dados dos alunos
    for _ in range(30):
        nome = input()
        idade = int(input())
        altura = float(input())

        nomes.append(nome)
        idades.append(idade)
        alturas.append(altura)

    # Cálculo da média de altura
    media = calcular_media(alturas)

    # Identificação dos alunos com mais de 13 anos e altura inferior à média
    alunos = alunos_abaixo_da_media(nomes, idades, alturas, media)

    print("MAIORES DE 13 ANOS COM ALTURA ABAIXO DA MÉDIA")
    # Exibição dos resultados
    for nome, idade, altura in alunos:
        print(nome)
        # print(idade)
        # print(f"{altura:.2f}")


if __name__ == '__main__':
    main()