def imprime_triangulo(linhas):
    for i in range(1, linhas + 1):
        print('*' * i)

linhas = int(input("Digite o número de linhas do triângulo: "))

imprime_triangulo(linhas)