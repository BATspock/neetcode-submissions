class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # good = set()

        # for t in triplets:
        #     if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
        #         continue

        #     for i, v in enumerate(t):
        #         if v == target[i]:
        #             good.add(i)

        # return len(good) == 3

        a = b = c = False
        for t in triplets:
            if t[0] <= target[0] and t[1] <= target[1] and t[2] <= target[2]:
                a = a or t[0] == target[0]
                b = b or t[1] == target[1]
                c = c or t[2] == target[2]
        return a and b and c