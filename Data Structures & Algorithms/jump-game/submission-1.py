class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # OPT = {}

        # def dfs(i):
        #     if i == len(nums) - 1:
        #         return True

        #     if i in OPT:
        #         return OPT[i]
            
        #     if nums[i] == 0:
        #         return False

        #     end = min(len(nums), i + nums[i] + 1)
        #     for j in range(i+1, end):
        #         if dfs(j):
        #             OPT[i] = True
        #             return True
        #     OPT[i] = False

        #     return False
        # return dfs(0)

        goal = len(nums) - 1
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        return goal == 0