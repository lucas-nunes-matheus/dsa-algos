class Solution:
    def most_frequent_digit(self, nums: list[str]) -> list[int]:
        counter = {}

        for num in nums:
            for c in num:
                if c.isnumeric():
                    counter[c] = counter.get(c, 0) + 1
        
        greatest_frequency = max(counter.values(), default=None)
        frequent_digits = [int(num) for num, freq in counter.items() if freq == greatest_frequency]
        
        return frequent_digits

s = Solution()
print(s.most_frequent_digit(["12", "13"]))
print(s.most_frequent_digit([]))
print(s.most_frequent_digit([""]))
print(s.most_frequent_digit(nums=["12a", "13"]))
print(s.most_frequent_digit(nums=["12", "13", "23"]))