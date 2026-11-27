def saudacao_personalizada(nome, saudacao = 'Olá'):
    print(saudacao + ', ' + nome + '!')

nome = input("Digite seu nome: ")
saudacao = input("Digite uma saudação (ou pressione Enter para usar a saudação padrão): ")

if saudacao == "":
    saudacao_personalizada(nome)
else:
    saudacao_personalizada(nome, saudacao)