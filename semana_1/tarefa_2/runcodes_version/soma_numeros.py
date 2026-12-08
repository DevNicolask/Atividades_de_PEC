def soma(a, b):
    return a + b


def main():
    # Entrada de dados
    numero_1 = float(input())
    numero_2 = float(input())

    # Saída de dados
    print(f"{soma(numero_1, numero_2):.2f}")


if __name__ == '__main__':
    main()