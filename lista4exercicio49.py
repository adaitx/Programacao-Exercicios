def somar_impares(inicio, fim):
    soma = 0

    for numero in range(inicio, fim + 1):
        if numero % 2 != 0:
            soma += numero
    return soma

inicio = int(input("Digite o número inicial: "))
fim = int(input("Digite o número final: "))

resultado = somar_impares(inicio, fim)
print('A soma dos números ímpares entre', inicio, 'e', fim, 'é:', resultado)