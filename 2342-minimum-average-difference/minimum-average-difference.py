class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        left_sum = 0
        min_diff = float('inf')
        ans = 0
        n = len(nums)

        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)

            right_sum = total - left_sum
            right_avg = right_sum // (n - i - 1) if i != n - 1 else 0

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                ans = i

        return ans