class Solution:
    def canJump(self, nums: list[int]) -> bool:
        furthest = 0
        n = len(nums)

        for i in range(n):
            furthest = max(furthest, nums[i] + i)
            if furthest >= n - 1: 
                return True

            if nums[i] == 0 and furthest == i:
                return False

            
        return False