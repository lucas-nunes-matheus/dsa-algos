'''
Given a sentence with a string text and an integer threshold,
return the numbers of words that the length is less than or equal the threshold 

If the sentence is empty, return 0
If the threshold is less than 1, return 0
Sentence contains only alphanumeric, punctation and blank space characters
If a number appears in the sentence, like sentence = '21 pilots', '21' should be 
considered as a word w/ len == 2
I shall asked before about apostrophes
'''

class Solution:
    def read_words(self, sentence: str, threshold: int) -> int:
        total = 0

        for s in sentence.split():
            cleaned = "".join(c for c in s if c.isalnum())
            if cleaned and len(cleaned) <= threshold:
                total += 1          

        return total

s = Solution()
print(s.read_words("This, that, those... I really don't how to use it properly", 3))
print(s.read_words("                  ", 4))
print(s.read_words(".,.,.,.,.,.,.,.,.,.,.,a b", 1))
print(s.read_words("A man, a plan, a canal: Panama", -1))
print(s.read_words("21 pilots", 2))
print(s.read_words("Test Answers = [1a, 2b, 3c, 4a]", 2))
