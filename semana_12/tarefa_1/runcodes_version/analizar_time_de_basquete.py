"""
Um time de basquete possui 12 jogadores. Deseja-se um programa que, dado o nome e a altura dos jogadores, determine:

a) O nome e a altura do jogador mais alto;
b) A média de altura do time;
c) Os jogadores com altura superior à média, listando o nome e a altura de cada um.
"""

def jogador_mais_alto(nomes, alturas):

    maior_altura = alturas[0]
    nome_jogador = nomes[0]

    for indice in range(12):
        if alturas[indice] > maior_altura:
            maior_altura = alturas[indice]
            nome_jogador = nomes[indice]

    return nome_jogador, maior_altura


def calcular_media(alturas):

    soma_das_alturas = 0

    for altura in alturas:
        soma_das_alturas += altura

    media_de_altura = soma_das_alturas / 12

    return media_de_altura


def jogadores_acima_da_media(nomes, alturas, media):

    jogadores = []

    for indice in range(12):
        if alturas[indice] > media:
            jogadores.append((nomes[indice], alturas[indice]))

    return jogadores


def main():

    nomes = []
    alturas = []

    # Leitura dos dados dos jogadores
    for _ in range(12):
        nome = input()
        altura = float(input())

        nomes.append(nome)
        alturas.append(altura)

    # Identificação do jogador mais alto
    nome_jogador, maior_altura = jogador_mais_alto(nomes, alturas)

    # Cálculo da média de altura
    media = calcular_media(alturas)

    # Identificação dos jogadores acima da média
    jogadores = jogadores_acima_da_media(nomes, alturas, media)

    # Exibição dos resultados
    print(f"JOGADOR MAIS ALTO DO TIME\n{nome_jogador}")
    print(f"{maior_altura:.2f}")
    print(f"ALTURA MÉDIA DO TIME\n{media:.2f}")

    print("JOGADORES MAIS ALTOS QUE A MÉDIA DO TIME")
    for nome, altura in jogadores:
        print(nome)
        print(f"{altura:.2f}")


if __name__ == '__main__':
    main()