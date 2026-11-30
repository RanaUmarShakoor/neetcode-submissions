class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        p = 0
        n = len(prices)


        for i in range(n):

            for j in range(i, n):
                t = prices[j] - prices[i]
                if t > 0:
                    p = max(p, t)

        return p