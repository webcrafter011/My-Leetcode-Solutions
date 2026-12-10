class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        mappings = {}
        for i in range(n):
            mappings[nums[i]] = i
        
        for old, new in operations:
            i = mappings[old]
            nums[i] = new
            mappings[new] = i
        
        return nums
