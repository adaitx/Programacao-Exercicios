def fatorial_iterativo(n):
    resultado = 1
    contador = 1

    while contador <= n:
        resultado = resultado * contador
        contador = contador + 1
    return resultado

numero = int(input("Digite um número inteiro não negativo: "))
resultado = fatorial_iterativo(numero)

print("O fatorial de", numero, "é:", resultado)