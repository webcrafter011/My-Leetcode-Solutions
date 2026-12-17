class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        i = j = 0
        g.sort()
        s.sort()
        maxi = 0

        while i < len(g) and j < len(s):
            if s[j] >= g[i]:
                maxi += 1
                i += 1
            
            j += 1       

        return maxi