import heapq

class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)
        heapq.heapify(hand)

        while hand:
            el = heapq.heappop(hand)

            if count[el] > 0:
                grp = 0
                while count[el]:
                    count[el] -= 1
                    el += 1
                    grp += 1
                    if grp == groupSize: 
                        break

                if grp < groupSize: return False
                
        return False if hand else True

