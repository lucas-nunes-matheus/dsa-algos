# sum([1, 2, 3, 4, 5]) <--> sum([1]) + sum([2, 3, 4, 5]) <--> sum([1, 2]) + sum([3, 4, 5])

# conventional recursion
def sum_list(nums: list) -> int:

    if len(nums) == 0:
        return 0
    
    return nums[0] + sum_list(nums[1:])

"""
sum([1,2,3,4,5]) ->
1 + sum(2,3,4,5) ->
1 + (2 + sum(3,4,5) ) ->
1 + (2 + (3 + sum(sum(4,5) ))) ->
1 + (2 + (3 + (4 + sum(5) )))) ->
1 + (2 + (3 + (4 + (5 + sum([]) ))))) ->
1 + (2 + (3 + (4 + (5 + (0) ))))) ->
1 + (2 + (3 + (4 + (5) )))) ->
1 + (2 + (3 + (9) ))) ->
1 + (2 + (12) )) ->
1 + (14) ->
(15)
"""

ex1 = sum_list([1])
ex2 = sum_list([1,2])
ex3 = sum_list([1,2,3,4,5])
ex4 = sum_list([1,2,3,4,5,6,7,8,9,10])

print(f"ex1: {ex1}")
print(f"ex2: {ex2}")
print(f"ex3: {ex3}")
print(f"ex4: {ex4}")