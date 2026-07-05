def tem_repetido(nums):
    contador = {}

    for num in nums:
        if num in contador:
            contador[num] += 1
            return True
        else:
            contador[num] = 1
            
        
    return False


print(tem_repetido([1,2,3,3,4]))
print(tem_repetido([1,2,3,4,5]))
