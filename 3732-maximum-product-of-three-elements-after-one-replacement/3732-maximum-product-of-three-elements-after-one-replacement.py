class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        rep = 10 ** 5

        nums.sort()
        maxi = float('-inf')

        # first three last 0
        smallest, largest1, largest2 = sorted([abs(nums[0]), abs(nums[1]), abs(nums[2])])

        maxi = max(maxi, rep * largest1 * largest2)

        if len(nums) == 3:
            return maxi

        # first 2 last 1 
        smallest, largest1, largest2 = sorted([abs(nums[0]), abs(nums[1]), abs(nums[-1])])

        maxi = max(maxi, rep * largest1 * largest2)

        # first 1 last 2 
        smallest, largest1, largest2 = sorted([abs(nums[0]), abs(nums[-2]), abs(nums[-1])])

        maxi = max(maxi, rep * largest1 * largest2)

        # first 0 last 3
        smallest, largest1, largest2 = sorted([abs(nums[-3]), abs(nums[-2]), abs(nums[-1])])

        maxi = max(maxi, rep * largest1 * largest2)

        return maxi