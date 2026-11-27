saldo = 500

def sacar(saldo, valor_saque):
    if valor_saque <= saldo:
        saldo = saldo - valor_saque
        return saldo
    else:
        return "Saldo insuficiente."

valor_saque = float(input("Digite o valor do saque: R$ "))
resultado = sacar(saldo, valor_saque)

print('Resultado do saque: R$', resultado)