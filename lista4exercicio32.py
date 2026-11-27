def media_ponderada(nota1, nota2, peso1 = 1, peso2 = 1):
    return (nota1 * peso1 + nota2 * peso2) / (peso1 + peso2)

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

peso1 = input("Digite o peso da primeira nota (padrão é 1): ")
peso2 = input("Digite o peso da segunda nota (padrão é 1): ")

if peso1 == '':
    peso1 = 1
if peso2 == '':
    peso2 = 1

resultado = media_ponderada(peso2 = float(peso2), nota1 = nota1, nota2 = nota2, peso1 = float(peso1))

print("A média ponderada é:", resultado)