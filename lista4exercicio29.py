def classificar_nota(nota):
    if nota >=9:
        return "A"
    elif nota >=7:
        return "B"
    elif nota >=5:
        return "C"
    else:
        return "D"

nota = float(input("Digite a nota do aluno: "))

if nota < 0 or nota > 10:
    print("Nota inválida. Digite uma nota entre 0 e 10.")
else:
    resultado = classificar_nota(nota)
    print("O conceito do aluno é:", resultado)