# CONSTRAINTS
# n == height.length
# 2 <= n <= 10^5
# 0 <= height[i] <= 10^4

class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l = 0
        area = 0

        while l < n-1:
            r = l+1
            while r < n:
                curArea = height[l] * (r-l)
                area = max(area, curArea)
                r +=1
            l +=1

        return area

s = Solution()
print(s.maxArea([1,8,6,2,5,4,8,3,7]))

# Analyzing the examples
# Input: height = [1,8,6,2,5,4,8,3,7]
# Output: 49

# Given:
# [height[i], height[j]], (i < j)
# maxArea = height[i]**2

# Brute force solution:
# Iterating from the first elem, compare it w/ each of the following and storage the max value
# In this case, what are the index of the max values doesn't matter, then, we need only the val

