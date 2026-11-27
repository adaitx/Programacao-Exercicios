def inverter_numero(n):
    invertido = 0

    while n > 0:
        digito = n % 10
        invertido = invertido * 10 + digito
        n = n // 10
    return invertido

numero = int(input("Digite um número inteiro: "))
resultado = inverter_numero(numero)

print("O número invertido é:", resultado)