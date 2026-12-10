class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        mappings = {}
        for i in range(n):
            mappings[nums[i]] = i
        
        
        for op in operations:
            i = mappings[op[0]]
            del mappings[op[0]]
            mappings[op[1]] = i
        
        for key, val in mappings.items():
            nums[val] = key
        
        return nums
