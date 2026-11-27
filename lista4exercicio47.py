def contar_multiplos(inicio, fim, multiplo):
    contador = 0

    for numero in range(inicio, fim + 1):
        if numero % multiplo == 0:
            contador = contador + 1
    return contador


inicio = int(input("Digite o número inicial: "))
fim = int(input("Digite o número final: "))
multiplo = int(input("Digite o múltiplo que deseja procurar: "))

resultado = contar_multiplos(inicio, fim, multiplo)

print("Quantidade de múltiplos encontrados:", resultado)