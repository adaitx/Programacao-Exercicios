def somadigitos(n):
    soma = 0

    while n > 0:
        digito = n % 10
        soma = soma + digito
        n = n // 10
    return soma

numero = int(input("Digite um número inteiro: "))
resultado = somadigitos(numero)

print("A soma dos dígitos do número é:", resultado)