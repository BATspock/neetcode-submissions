class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        OPT = {} # (i, pending)

        def dfs(i, pending):
            if i >= len(coins):
                return 0
            if pending < 0:
                return 0
            if pending == 0:
                return 1

            if (i, pending) in OPT:
                return OPT[(i, pending)]

            ways = dfs(i, pending - coins[i])

            if i+1 < len(coins):
                ways+=dfs(i+1, pending)

            OPT[(i, pending)] = ways

            return OPT[(i, pending)]

        return dfs(0, amount)