class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt = Counter(s)
        counts = []
        for key, val in cnt.items():
            counts.append(val)

        counts.sort()
        dels = 0
        dists = len(counts)
        if len(cnt) <= k: return 0

        for i in range(dists):  
            if dists - i == k:
                return dels
            
            dels += counts[i]
        
        return dels