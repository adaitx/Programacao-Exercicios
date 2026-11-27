def mdc(a, b):
    while b != 0:
        resto = a % b
        a = b
        b = resto
    return a

def mmc(a, b):
    return (a * b) / mdc(a, b)

numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

resultado = mmc(numero1, numero2)

print("O mínimo múltiplo comum (MMC) é:", resultado)