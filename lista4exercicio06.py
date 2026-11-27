def divisao(a,b):
    return float(a) / float(b)

numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

if numero2 == 0:
    print("Erro: Divisão por zero não é permitida.")
else:
    resultado = divisao(numero1, numero2)
    print("A divisão dos números é:", resultado)