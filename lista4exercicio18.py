def fahrenheit_para_celsius(f):
    celsius = (f - 32) * 5/9
    return celsius

fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
resultado = fahrenheit_para_celsius(fahrenheit)

print('A temperatura em Celsius é: ' + str(resultado) + '°C')