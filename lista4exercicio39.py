def conta_vogais(palavra):
    vogais = 'aeiouAEIOU'
    contador = 0

    for letra in palavra:
        if letra in vogais:
            contador = contador + 1
    return contador

palavra = input("Digite uma palavra: ")
resultado = conta_vogais(palavra)

print("O número de vogais na palavra é:", resultado)