def juros_compostos(capital, taxa, tempo):
    montante = capital * (1 + taxa) ** tempo
    return montante

capital = float(input("Digite o capital inicial: "))
taxa = float(input("Digite a taxa de juros (em %): ")) / 100
tempo = float(input("Digite o tempo (em meses): "))

resultado = juros_compostos(capital, taxa, tempo)
print("O montante final é: R$", resultado)