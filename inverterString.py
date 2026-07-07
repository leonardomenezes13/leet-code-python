def inverter(texto):
    invertida = ""

    for letra in texto:
        invertida = letra + invertida

    return invertida 
    

print(inverter("alura"))