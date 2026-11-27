def somar_pares(inicio, fim):
    soma = 0

    for i in range(inicio, fim + 1):
        if i % 2 == 0:
            soma += i
    return soma

inicio = int(input("Digite o número inicial: "))
fim = int(input("Digite o número final: "))

resultado = somar_pares(inicio, fim)
print('A soma dos números pares entre', inicio, 'e', fim, 'é:', resultado)