class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buy = 0
        cur = 0
        n = len(prices)

        # increment the cur pointer
        # we'll check a condition to move the buy pointer
        # we'll take a count of profit
        # therefore, its a clearly two pointer based solution

        # [0,1,2] len = 3, cur = 2
        while cur < n-1:
            cur +=1
            if prices[cur] < prices[buy]:
                buy = cur
            profit = max(profit, prices[cur]-prices[buy])

        return profit