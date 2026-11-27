def calcular_desconto(valor, percentual = 10):
    desconto = valor * (percentual / 100)
    valor_com_desconto = valor - desconto
    return valor_com_desconto

valor = float(input("Digite o valor do produto: "))
percentual = input("Digite o percentual de desconto (ou pressione Enter para 10%): ")

if percentual == "":
    resultado = calcular_desconto(valor)
else:
    resultado = calcular_desconto(valor, float(percentual))

print('Valor com desconto: R$', resultado)