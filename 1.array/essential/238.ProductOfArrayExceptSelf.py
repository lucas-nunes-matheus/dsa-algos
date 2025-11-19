20.ValidParentheses.py# list = [1,2,3,4,5]
# two_first_elems = list[:2]
# middle_of_list = list[2:3]
# two_last_elems = list[3:]

# print("The original list is: ", list)
# print("The two first elements are: ", two_first_elems)
# print("The elem in the middle of list is: ", middle_of_list)
# print("The two last elements are: ", two_last_elems)

# slice list in python is list[start:stop:step=1]
# start is inclusive, stop is not inclusive and step default is 1

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # Logical to solve the exercise 
        # nums = [1,2,3,4]
        # output = [24,12,8,6]

        # pre = nums[:i]
        # suf = [i+1:]

        # pre = [1, 1, 2, 6]
        # suf = [24, 12, 4, 1]

        # result[i] = pre[i]*suf[i]

        # ===
        # we start at index =0:
        # preArr -> starts with 1, after, product *= index-1
        # sufArr -> starts with 1, after, product *= index-1

        n = len(nums)
        pre = [0]*n
        pre[0] = 1
        
        suf = [0]*n
        suf[n-1] = 1

        result = [0]*n
        product = 1

        for i in range(1, n):
            product *=nums[i-1]
            pre[i] = product

        product = 1
        for i in range(n-2, -1, -1):
            product *= nums[i+1]
            suf[i] = product

        for i in range(n):
            result[i] = pre[i]*suf[i]

        return result

    # This solution can be memory optimized by using a single arr to pre compute the prefixes and sufixes
    # Doing that, one for loop is ommited too, then, it's also temporaly optimized 