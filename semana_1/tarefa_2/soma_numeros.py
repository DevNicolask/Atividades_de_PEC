def soma(a, b):
    return a + b


def main():
    # Entrada de dados
    numero_1 = int(input("Digite o primeiro número: "))
    numero_2 = int(input("Digite o segundo número: "))

    # Saída de dados
    print(f"A soma entre {numero_1} e {numero_2} é {soma(numero_1, numero_2)}")


if __name__ == '__main__':
    main()