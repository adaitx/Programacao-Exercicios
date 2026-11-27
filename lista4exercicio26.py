def saudacao_por_hora(hora):
    if hora >= 6 and hora < 12:
        return "Bom dia"
    elif hora >= 12 and hora < 18:
        return "Boa tarde"
    else:
        return "Boa noite"

hora = int(input("Digite a hora (0 a 23): "))
resultado = saudacao_por_hora(hora)

print(resultado)