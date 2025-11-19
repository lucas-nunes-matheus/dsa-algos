class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        _map = {}
        _max = (0, 0)

        for i in range(n):
            if _map.get(nums[i]) != None:
                _map[nums[i]] += 1
            else:
                _map[nums[i]] = 1

        for key, value in _map.items():
            if value > _max[1]:
                _max = (key, value)

        return _max[0]






# Checking the solution, with some test cases
s = Solution()

cases = [[3,2,3], [2,2,1,1,1,2,2]]
results = [3, 2]

for c in range(len(cases)):
    result = s.majorityElement(cases[c])
    if result != results[c]:
        print(f"Test case {c}: Failed")
        print(f"Output: {result}")
    else:
        print(f"Test case {c}: Success")
        print(f"Output: {result}")