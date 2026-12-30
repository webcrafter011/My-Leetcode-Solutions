class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        cnt = Counter(arr)

        i = 1
        for st in arr:
            if cnt[st] == 1:
                if i == k:
                    return st
                i += 1
        
        return ''

