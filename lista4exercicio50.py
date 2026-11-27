def classificar_triangulo(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return "Os lados devem ser positivos."
    
    if a + b <= c or a + c <= b or b + c <= a:
        return "Não é um triângulo válido."
    
    if a == b == c:
        return "Triângulo equilátero"
    elif a == b or b == c or a == c:
        return "Triângulo isósceles"
    else:
        return "Triângulo escaleno"

a = float(input('Digite o comprimento do primeiro lado do triângulo: '))
b = float(input('Digite o comprimento do segundo lado do triângulo: '))
c = float(input('Digite o comprimento do terceiro lado do triângulo: '))

print(classificar_triangulo(a, b, c))