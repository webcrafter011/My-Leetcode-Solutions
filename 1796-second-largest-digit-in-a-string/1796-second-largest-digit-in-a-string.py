class Solution:
    def secondHighest(self, s: str) -> int:
        h = {}

        for c in s:
            if c.isdigit():
                h[c] = h.get(c, 0) + 1
        
        arr = []
        for key, val in h.items():
            arr.append(key)
        
        arr.sort(reverse=True)
        
        if len(arr) <= 1:
            return -1
        
        return int(arr[1])