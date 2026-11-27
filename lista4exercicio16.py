def perimetro_retangulo(base, altura):
    return 2 * (base + altura)

base = float(input("Digite a base do retângulo: "))
altura = float(input("Digite a altura do retângulo: "))

if base <= 0 or altura <= 0:
    print("A base e a altura devem ser números positivos.")
elif base == altura:
    print("A base e a altura são iguais. O retângulo é um quadrado.")
else:
    perimetro = perimetro_retangulo(base, altura)
    print("O perímetro do retângulo é:", perimetro)