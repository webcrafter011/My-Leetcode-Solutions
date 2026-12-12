class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        abs_num = [abs(num) for num in nums]
        abs_num.sort()
        
        return 10 ** 5 * abs_num[-1] * abs_num[-2]