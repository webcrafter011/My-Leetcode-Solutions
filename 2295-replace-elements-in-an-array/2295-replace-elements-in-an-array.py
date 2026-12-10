class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        mappings = {}
        for i in range(n):
            mappings[nums[i]] = i
        
        for old, new in operations:
            nums[mappings[old]] = new
            mappings[new] = mappings[old]
        
        return nums
