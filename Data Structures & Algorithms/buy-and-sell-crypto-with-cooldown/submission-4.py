class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}

        def dfs(i, buying):
            if i >= len(prices):
                return 0
            
            if (i, buying) in dp:
                return dp[(i, buying)]
            
            cooldown = dfs(i + 1, buying)
            if buying:
                profit = dfs(i + 1, False) - prices[i]
                dp[(i, buying)] = max(profit, cooldown)
            else:
                sell = dfs(i + 2, True) + prices[i]
                notSell = dfs(i + 1, False)
                dp[(i, buying)] = max(sell, notSell)
            return dp[(i, buying)]
        return dfs(0, True)