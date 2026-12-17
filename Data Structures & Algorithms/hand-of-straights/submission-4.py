class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # if len(hand)%groupSize != 0:
        #     return False

        # count = Counter(hand)
        # hand.sort()
        # for num in hand:
        #     if count[num]:
        #         for i in range(num, num + groupSize):
        #             if not count[i]:
        #                 return False
        #             count[i]-=1
        # return True
        
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)

        for card in hand:
            start = card
            # Walk backward to find the smallest available card in this chain
            while count[start - 1] > 0:
                start -= 1

            # Process all straights starting from 'start' up to 'card'
            while start <= card:
                need = count[start]
                if need > 0:
                    for curr in range(start, start + groupSize):
                        if count[curr] < need:
                            return False
                        count[curr] -= need
                start += 1

        return True
