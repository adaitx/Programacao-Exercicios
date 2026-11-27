def celsius_para_fahrenheit(c):
    fahrenheit = (c * 9/5) + 32
    return fahrenheit

celsius = float(input("Digite a temperatura em Celsius: "))

resultado = celsius_para_fahrenheit(celsius)

print('A temperatura em Fahrenheit é: ' + str(resultado) + '°F')