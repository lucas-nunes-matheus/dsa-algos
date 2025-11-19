'''
Input:
grades = [
    ["Lucas", 100],
    ["Maria", 95],
    ["Lucas", 80],
    ["John", 60]
]
Output:
["Maria", 95]
'''

class Solution:
    def best_average(self, grades: list[list[str | float]]) -> list[str, float]:
        counter = {}

        for student, grade in grades:
            if counter.get(student) is not None:
                counter[student][0] += grade
                counter[student][1] += 1
            else:
                counter[student] = [grade, 1]

        averages = [[student, total/count] for student, [total, count] in counter.items()]
        
        max_average = max(averages, key=lambda x: x[1])
        
        ans = []
        for st, avg in averages:
            if avg == max_average[1]:
                ans.append([st, avg])

        # best_student, best_avg = max(counter.items(), key=lambda x: x[1][0]/x[1][1])
        ans.sort()
        return ans
    
s = Solution()
print(s.best_average([
    ["Lucas", 100],
    ["Pedro", 90],
    ["Pedro", 100],
    ["Maria", 95],
    ["Lucas", 80],
    ["John", 60],
]))