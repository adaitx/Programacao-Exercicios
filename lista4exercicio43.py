def celsius_para_fahrenheit(c):
    f = (c * 9/5) + 32
    return f

def gerar_tabela_conversao(inicio, fim, passo = 10):
    print('Tabela de Conversão de Celsius para Fahrenheit')
    print('---------------------------------------------')
    print('Celsius | Fahrenheit')
    print('---------------------------------------------')
    
    for celsius in range(inicio, fim + 1, passo):
        fahrenheit = celsius_para_fahrenheit(celsius)
        print(celsius, '°C | ', fahrenheit, '°F')
              
inicio = int(input("Digite a temperatura inicial em Celsius: "))
fim = int(input("Digite a temperatura final em Celsius: "))

print()
gerar_tabela_conversao(inicio, fim)