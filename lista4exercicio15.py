def area_retangulo(base, altura):
    return base * altura

base = float(input("Digite a base do retângulo: "))
altura = float(input("Digite a altura do retângulo: "))

if base <= 0 or altura <= 0:
    print("A base e a altura devem ser números positivos.")
elif base == altura:
        print("A base e a altura são iguais. O retângulo é um quadrado.")
else:
    resultado = area_retangulo(base, altura)
    print("A área do retângulo é:", resultado)