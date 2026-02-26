resp = input("Voce vai passar de ano? s/N:")
resultado = bool(resp)

print("Resposta" , resp)
print("Resultado " , resultado)

resp = input("Voce vai passar de ano? s/N: "). strip().lower()

resultado = resp in ("s" , "sim" , "sim" , "SIM")

print("Resultado ", resultado)
print(type(resultado))