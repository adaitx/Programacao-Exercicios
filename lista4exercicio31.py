CONTADOR = 0

def incrementar_contador():
    global CONTADOR
    CONTADOR += 1

for i in range(5):
    incrementar_contador()

print("O valor do contador é:", CONTADOR)