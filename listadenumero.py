def maior_numero(lista):
    maior = lista[0]

    for num in lista:
        if num > maior:
            maior = num

    return maior


print(maior_numero([1,2,3,4,5,6,7,8,9]))