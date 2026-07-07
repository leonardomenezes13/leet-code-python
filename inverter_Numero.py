def inverter_num(nums):
    inverter = []

    for num in nums: 
        inverter  = [num] + inverter

    return inverter


print(inverter_num([1,2,3,4,5,6,7,8]))
