class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        
        chars = {}

        for m in magazine:
            if chars.get(m) == None:
                chars[m] = 1
            else:
                chars[m] += 1
        print(chars)


        for r in ransomNote:
            if chars.get(r) == None:
                return False
            else:
                if chars[r] > 0:
                    chars[r] -= 1
                else:
                    return False
        
        return True

s = Solution()

ransomNotes = ["a", "aa", "aa"]
magazines = ["b", "ab", "aab"]
results = [False, False, True]

for i in range(len(ransomNotes)):
    r = s.canConstruct(ransomNotes[i], magazines[i])
    m = "Case Test " + str(i+1) + ": "
    m = m + "Sucess" if r == results[i] else m + "Failed"  
    print(m)

    

                                