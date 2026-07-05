def contar_palavra(frase):
    contador = {}

    palavras = frase.split()


    for palavra in palavras:
        if palavra in contador:
            contador[palavra] += 1
        else:
            contador[palavra] = 1

    return contador
    
print(contar_palavra("eu gosto de python e eu gosto de java"))
    