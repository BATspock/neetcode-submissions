class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        OPT = {} # (i, cur_sum)

        def dfs(i, cur):
            if i >= len(nums) and cur == target:
                return 1
            elif i >= len(nums) and cur != target:
                return 0

            if (i, cur) in OPT:
                return OPT[(i, cur)]

            ways = dfs(i + 1, cur + nums[i]) + dfs(i + 1, cur - nums[i])

            OPT[(i, cur)] = ways

            return OPT[(i, cur)]
        
        return dfs(0,0)