def maior(nums):
    maior = nums[0]

    for num in nums:
        if num > maior:
            maior = num

    return maior

print(maior([1,2,3,4,5]))