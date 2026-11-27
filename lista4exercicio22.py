def potencia(base, expoente = 2):
    return base ** expoente

base = float(input("Digite a base: "))
expoente = input("Digite o expoente (ou pressione Enter para calcular o quadrado): ")

if expoente == "":
    resultado = potencia(base)
else:
    resultado = potencia(base, float(expoente))

print('Resultado:', resultado)