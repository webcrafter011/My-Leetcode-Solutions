class MedianFinder:
    def __init__(self):
        self.l = []
        self.r = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.l, -num)
        if self.l and self.r and -self.l[0] > self.r[0]:
            val = -heapq.heappop(self.l)
            heapq.heappush(self.r, val)

        if len(self.l) > len(self.r) + 1:
            val = -heapq.heappop(self.l) 
            heapq.heappush(self.r, val)
        if len(self.l) + 1 < len(self.r):
            val = heapq.heappop(self.r)
            heapq.heappush(self.l, -val)

    def findMedian(self) -> float:
        if len(self.l) > len(self.r):
            return -self.l[0]
        if len(self.r) > len(self.l):
            return self.r[0]
        
        return (-self.l[0] + self.r[0]) / 2

 


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()