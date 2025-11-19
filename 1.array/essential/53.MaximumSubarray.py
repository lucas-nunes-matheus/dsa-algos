class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxSub = nums[0]
        curSum = 0

        for n in nums:
            if curSum < 0:
                curSum = 0
            curSum += n
            maxSub = max(maxSub, curSum)

        return maxSub

solution = Solution()
print(solution.maxSubArray([5,4,-1,7,8]))

# A ideia por trás da solução desse exercício é:
# Vamos iniciar uma variável para o maior SubArray 'maxSub'
# E uma para a soma atual 'curSum'
# Vamos iterar elemento a elemento no arr 'nums' e somar o valor do elemento no curSum
# Vamos verificar o curSum:
# Caso ele seja menor do que zero, isso significa que o 'prefixo' (subarray com os elementos antes do elemento atual tem uma soma resultante negativa, o que não é interessante para soma máxima, podemos desconsiderar)
# Caso ele seja maior do que zero, isso significa que o maxSub até o momento é vantajoso (a soma de todos os elementos é maior que zero)
# De qualquer forma, a fim de capturar todas os casos, até aqueles em que só existem elementos negativos no array, o maxSub é avaliado a cada iteração.

# Solução: Pelo Neetcode;