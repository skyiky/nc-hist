class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        memo = {}

        # dfs(i, hold) = maximum additional profit achievable from day i onward, entering day i either hold (True) or not hold (False) a stock.
        def dfs(i: int, hold: bool) -> int:
            if i >= n:
                return 0
            
            if (i, hold) in memo:
                return memo[(i, hold)]

            if hold:
                sell = prices[i] + dfs(i+2, False)
                skip = dfs(i+1, True)
                memo[(i, hold)] = max(sell, skip)
            else:
                buy = -prices[i] + dfs(i+1, True)
                skip = dfs(i+1, False)
                memo[(i, hold)] = max(buy, skip)
            
            return memo[(i, hold)]


        return dfs(0, False)