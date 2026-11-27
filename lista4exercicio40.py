def eh_palindromo(palavra):
    palavra = palavra.lower()
    return palavra == palavra[::-1]

texto = input("Digite uma palavra: ")
resultado = eh_palindromo(texto)

print("A palavra é um palíndromo:", resultado)