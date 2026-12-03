class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        OPT = {} # (i, buying)
        # sell -> i + 2
        # cooldown - > i + 1

        def dfs(i, buying):
            if i >= len(prices):
                return 0

            if (i, buying) in OPT:
                return OPT[(i, buying)]

            if buying:
                buy = dfs(i+1, not buying) - prices[i]
                cooldown = dfs(i + 1, buying)
                OPT[(i, buying)] = max(buy, cooldown)
            else:
                sell = dfs(i + 2, not buying) + prices[i]
                cooldown = dfs(i + 1, buying)
                OPT[(i, buying)] = max(sell, cooldown)

            return OPT[(i, buying)]

        return dfs(0, True)