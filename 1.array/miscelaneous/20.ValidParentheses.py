class Solution:
    def isValid(self, s: str) -> bool:
        # We assign a list to store the parentheses as a stack   
        stack = []

        # We get the length of given string 's' to iterate by it
        n = len(s)
        if (n % 2) != 0:
            return False

        # Char by char, we check if its an opening parentheses, we put that in the stack
        # If it's a closing parentheses, the previous char must be its corresponding opening parentheses
        # First step: to stack all available openings parentheses
        for i in range(n):
            if s[i] == "(" or s[i] == "[" or s[i] == "{":
                stack.append(s[i])

            # Step 2: Unstack all corresponding elements
            # If the current item (closing) is not correponding the previous (opening), we return False 
            elif s[i] == ")" or s[i] == "]" or s[i] == "}":
                
                # We check if there is something in order to unstack 
                if len(stack) > 0:
                    c = stack.pop()                    

                    match c:
                        case "(":
                            c = ")"
                        case "[":
                            c = "]"
                        case "{": 
                            c = "}"
                        case _:
                            return -1

                    if s[i] != c:
                        return False

                else: 
                    return False
                
        if len(stack) != 0:
            return False

        return True

# Checking the solution, with some test cases
s = Solution()

cases = ["()", "()[]{}", "(]", "([])"]
results = [True, True, False, True]

for c in range(len(cases)):
    result = s.isValid(cases[c])
    if result != results[c]:
        print(f"Test case {c}: Failed")
        print(f"Output: {result}")
    else:
        print(f"Test case {c}: Success")
        print(f"Output: {result}")