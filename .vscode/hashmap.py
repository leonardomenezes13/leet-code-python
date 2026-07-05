def quantas_vezes(nums):
    contador = {}

    for num in nums:
        if num in contador:
            contador[num] += 1
        else:
            contador[num] = 1

    return contador
    
print(quantas_vezes([1,2,2,2,2,2,2,5,5,6,6]))

    
    

    
