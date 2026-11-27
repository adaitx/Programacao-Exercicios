def area_circulo(raio, pi = 3.14):
    area = pi * (raio ** 2)
    return area

raio = float(input("Digite o raio do círculo: "))
pi = input("Digite o valor de pi (ou pressione Enter para usar o valor padrão 3.14): ")

if pi == "":
    resultado = area_circulo(raio)
else:
    resultado = area_circulo(raio, float(pi))

print("A área do círculo é:", resultado)