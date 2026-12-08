class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # sums and averages going forward and backward in a single pass
        n = len(nums)
        avg_f = [0] * (n + 1)
        avg_b = [0] * (n + 1)
        sum_f = sum_b = 0
        mini = float('inf')
        res = 0

        for i in range(n):
            sum_f += nums[i]
            sum_b += nums[n - i - 1]

            avg_f[i] = sum_f // (i + 1)
            avg_b[n - i - 1] = sum_b // (i + 1)

        
        for i in range(n):
            curr_diff = abs(avg_f[i] - avg_b[i + 1])
            
            if mini > curr_diff:
                mini = curr_diff
                res = i
            
            if mini == 0:
                return i
        
        return res