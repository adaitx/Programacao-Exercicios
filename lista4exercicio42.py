def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= imc <= 24.9:
        return "Peso normal"
    elif 25 <= imc <= 29.9:
        return "Sobrepeso"
    else:
        return "Obesidade"

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    classificacao = classificar_imc(imc)   
    return classificacao

peso = float(input("Digite o peso em kg: "))
altura = float(input("Digite a altura em metros: "))

resultado = calcular_imc(peso, altura)

print('--------------------------------')
print("Classificação:", resultado)