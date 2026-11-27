def exibir_linha(caractere, quantidade):   
    linha = caractere * quantidade
    print(linha)

caractere = input("Digite um caractere: ")
quantidade = int(input("Digite a quantidade de vezes que deseja exibir o caractere: "))

exibir_linha(caractere, quantidade)