class Solution:
    def greatest_product(self, nums: list[int]) -> int:
        if len(nums) < 2:
            return 0
        
        max_product = float("-inf")
        for i in range(1, len(nums)):
            max_product = max(max_product, nums[i]*nums[i-1])
        
        return max_product
    
s = Solution()
print(s.greatest_product([3, 6, -2, -5, 7, 3]))
print(s.greatest_product(nums=[-1, -3, -5, -2]))
print(s.greatest_product(nums=[0, -1, -2, -3, 0]))
print(s.greatest_product(nums=[]))