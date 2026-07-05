def contar_letras(palavra):
    contador = {}

    for letras in palavra:
        if letras in contador:
            contador[letras] += 1
        else:
            contador [letras] = 1
    return contador

print(contar_letras("banana"))