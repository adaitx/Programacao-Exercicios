def exibir_tabuada(numero, limite = 10):
    for i in range(1, limite + 1):
        resultado = numero * i
        print(numero, 'x', i, '=', resultado)

numero = int(input("Digite um número para exibir a tabuada: "))
limite = input("Digite o limite da tabuada (padrão é 10): ")

if limite == '':
    exibir_tabuada(numero)
else:
    exibir_tabuada(numero, int(limite))