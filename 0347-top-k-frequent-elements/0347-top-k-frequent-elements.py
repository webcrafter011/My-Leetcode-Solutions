class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        cnt = Counter(nums)
        heap = []
        for num in cnt.keys():
            heapq.heappush(heap, [-cnt[num], num])
        
        res = []
        while k:
            res.append(heapq.heappop(heap)[1])
            k -= 1
        
        return res