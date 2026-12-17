class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        i = j = 0
        g.sort()
        s.sort()
        maxi = 0

        while i < len(g) and j < len(s):
            while j < len(s) and g[i] > s[j]:
                j += 1
            
            if j < len(s):
                maxi += 1
            
            i += 1
            j += 1
        
        return maxi