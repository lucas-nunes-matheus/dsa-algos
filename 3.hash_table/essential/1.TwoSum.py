class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        # [1, 2, 3, 4], target = 6
        # for 1 miss 5 (6-1), for 2 miss 4 (6-2), for 3 miss 3 (6-3), for 4 miss 2 (6-4)
        # we store miss' value for each element as key and the value is its index
        # we iterate by the array, subtract the target of the value, we find out how much miss until the target
        # then, we search for this value in the dictionary, if there is, we return the current idx and the returned value (idx of missing value)  

        n = len(nums)
        missing = {}

        for i in range(n):
            missing[nums[i]] = i
        
        for j in range(n):
            if missing.get(target-nums[j]) != None:
                if missing.get(target-nums[j]) != j:
                    return [j, missing.get(target-nums[j])]

        return -1