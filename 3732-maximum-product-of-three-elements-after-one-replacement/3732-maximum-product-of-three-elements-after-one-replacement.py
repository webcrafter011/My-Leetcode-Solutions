class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        rep = 10 ** 5

        abs_num = [abs(num) for num in nums]
        l1, l2 = heapq.nlargest(2, abs_num)
        
        return 10 ** 5 * l1 * l2