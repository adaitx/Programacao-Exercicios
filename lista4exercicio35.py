def mdc(a, b):
    while b != 0:
        resto = a % b
        a = b
        b = resto
    return a

numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))
resultado = mdc(numero1, numero2)

print("O máximo divisor comum (MDC) é:", resultado)