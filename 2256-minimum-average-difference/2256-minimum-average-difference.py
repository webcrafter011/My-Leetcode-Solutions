class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # sums and averages going forward and backward in a single pass
        n = len(nums)
        total = sum(nums)
        pre_sum = 0
        mini = float('inf')
        res = 0

        for i in range(n):
            pre_sum += nums[i]

            right_sum = total - pre_sum

            avg_f = pre_sum // (i + 1)
            avg_b = right_sum // (n - i - 1) if i < (n - 1) else 0

            curr_diff = abs(avg_f - avg_b)

            if mini > curr_diff:
                mini = curr_diff
                res = i

                if mini == 0:
                    return i 
        
        return res
