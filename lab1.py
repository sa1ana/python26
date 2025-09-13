def program(nums):
    total = 0
    for num in nums:
        if num == 13:
            break
        total += num
    return total
print(program([10, 5, 13, 20]))