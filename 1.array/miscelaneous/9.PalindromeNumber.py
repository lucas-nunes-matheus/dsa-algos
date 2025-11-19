class Solution:
    def isPalindrome(self, x: int) -> bool:

        # # # Solution 1
        # # We cast x from int to str
        # x = str(x)

        # # After that, we get the length of x
        # n = len(x)

        # # We assign 'y' with an empty string 
        # y = ""

        # # We iterate char by char on x and we reverse x string in y
        # for i in range(n-1, -1, -1):
        #     y += x[i] 

        # # Now, char by char on both strings, we compare them
        # # If it's different, we return False
        # for j in range(n):
        #     if x[j] != y[j]:
        #         return False

        # # Otherwise, we return True
        # return True

        # # # Solution 2
        # We cast the 'x' from int to str
        x = str(x)

        # We get the length of 'x' string
        n = len(x)

        # We assign 2 pointers, left and right, from 0 and n-1 (last index), respectively 
        l, r = 0, n-1

        # While left pointer was smaller than the lenght (until get the value of last index) 
        # Compare both, if different, return False
        while l < n:
            if x[l] != x[r]:
                return False

            # Update the pointers' values
            l += 1
            r -= 1

        # Otherwise, return True
        return True


# Checking the solution, with some test cases
s = Solution()

cases = [121, -121, 10]
results = [True, False, False]

for c in range(len(cases)):
    result = s.isPalindrome(cases[c])
    if result != results[c]:
        print(f"Test case {c}: Failed")
    else:
        print(f"Test case {c}: Success")