class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = ""
        n = len(strs)
        i = 0

        try:
            while True:
                for j in range(n-1):
                    if strs[j][i] != strs[j+1][i]:
                        return prefix
                        
                prefix += strs[0][i]
                i += 1

            return prefix
        except:
            return prefix

# Checking the solution, with some test cases
s = Solution()

cases = [["flower","flow","flight"], ["dog","racecar","car"]]
results = ["fl", ""]

for c in range(len(cases)):
    result = s.longestCommonPrefix(cases[c])
    if result != results[c]:
        print(f"Test case {c}: Failed")
        print(f"Output: {result}")
    else:
        print(f"Test case {c}: Success")
        print(f"Output: {result}")