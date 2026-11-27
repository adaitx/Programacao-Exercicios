senha_correta = "123456"

def validar_senha(senha_correta, tentativas = 3):
    while tentativas > 0:
        senha_digitada = input('Digite a senha: ')

        if senha_digitada == senha_correta:
            print('Senha correta! Acesso liberado.')
            return True
        else:
            tentativas -= 1
            print('Senha incorreta! Você tem ' + str(tentativas) + ' tentativas restantes.')
        
    print('Senha incorreta! Acesso bloqueado.')
    return False

validar_senha(senha_correta)