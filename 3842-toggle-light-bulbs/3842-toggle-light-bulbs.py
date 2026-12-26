class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        h = [0] * 101

        for b in bulbs:
            h[b] = 1 - h[b]
        
        res = []
        for i in range(1, 101):
            if h[i]:
                res.append(i)
        
        return res
        
