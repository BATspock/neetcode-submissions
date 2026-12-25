class Solution:
    def furthestBuilding(self, heights: list[int], bricks: int, ladders: int) -> int:
        # i - > i + 1 if heights[i+1] <= heights[i]

        # else:
        #     i + 1 if bricks >= hights[i+1] - heights[i]; bricks = heights[i + 1] - heights[i]
        #     i - > i + 1 ; lader -=1

        # memo = {}

        # def dfs(i, bricks, ladder):
        #     if i == len(heights) - 1:
        #         return i

        #     if (i, bricks, ladder) in memo:
        #         return memo[(i, bricks, ladder)]

        #     if i + 1 < len(heights):

        #         diff = heights[i+1] - heights[i]
        #         if diff <= 0:
        #             res = dfs(i+1, bricks, ladder)
        #         else:
        #             res = i
        #             if bricks >= diff:
        #                 res = max(res, dfs(i+1, bricks - diff, ladder))
        #             if ladder >= 1:
        #                 res = max(res, dfs(i + 1, bricks, ladder - 1))

        #         memo[(i, bricks, ladder)] = res

        #     return memo[(i, bricks, ladder)]

        # return dfs(0, bricks, ladders)

        #greedy approach use ladder untils bricks are requried

        # heap = []

        # for i in range(len(heights)-1):
        #     diff = heights[i+1] - heights[i]

        #     if diff > 0:
        #         heapq.heappush(heap, diff)
        #     if len(heap) > ladders:
        #         bricks -= heapq.heappop(heap)
        #     if bricks < 0:
        #         return i
        # return len(heights) - 1

        heap = []

        for i in range(len(heights) - 1):
            diff = heights[i + 1] - heights[i]
            if diff <= 0:
                continue
            bricks-=diff
            heapq.heappush_max(heap, diff)

            if bricks < 0:
                if ladders == 0:
                    return i
                ladders-=1
                bricks+=heapq.heappop_max(heap)

        return len(heights) - 1