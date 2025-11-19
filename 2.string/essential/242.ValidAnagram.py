class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # Get the length of string 's'
        n = len(s)

        # If the lengths of strings 's' and 't' are differents, return False
        if n != len(t):
            return False

        # Assign a dict to store every word as a key and the occurences as a value
        chars = {}

        # Iterate by the string 's' and store the key, value pairs
        for i in range(n):
            # If there is no a key as the selected letter, we add the letter as a new key
            if chars.get(s[i]) == None:
                chars[s[i]] = 1
            # Otherwise, add one unit in the value of selected letter's key
            else:
                chars[s[i]] += 1

        # Iterate by the second string 't' and compare each letter with the keys of dict 'chars'
        for j in range(n):
            # If there is no a value related to a key as the selected letter, return False
            if chars.get(t[j]) == None:
                return False

            # If there is, subtract one unit of selected letter key's value
            else:
                chars[t[j]] -= 1

        for c in chars.values():
            if c != 0:
                return False

        return True

# Analyzning memory and time complexities
# 1. memory: O(n+m) -> O(2n) -> O(n), n = m
#       mem: O(n)
# 2. time: 3 x O(n) -> O(n)
#      time: O(n)

# Optimize?