def sum_list(nums: list[int], total=0) -> int:

    if len(nums) == 0:
        return total

    return sum_list(nums[1:], total+nums[0])

"""
sum_list([1,2,3], 0) -> sum_list([2,3], 0+1)... 
sum_list([2,3], 1) -> sum_list([3], 1+2)...
sum_list([3], 3) -> sum_list([], 6)...
sum_list([], 6) -> 6

"""

ex1 = sum_list([1])
ex2 = sum_list([1,2])
ex3 = sum_list([1,2,3,4,5])
ex4 = sum_list([1,2,3,4,5,6,7,8,9,10])

print(f"ex1: {ex1}")
print(f"ex2: {ex2}")
print(f"ex3: {ex3}")
print(f"ex4: {ex4}")