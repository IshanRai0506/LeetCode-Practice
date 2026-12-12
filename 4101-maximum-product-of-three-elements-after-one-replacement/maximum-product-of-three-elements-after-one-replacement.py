
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        n = len(nums)
        ans = 0
        M = 100000

        # Replace one element with +100000
        ans = max(ans, M * nums[n-1] * nums[n-2])
        ans = max(ans, M * nums[0] * nums[1])

        # Replace one element with -100000
        ans = max(ans, -M * nums[0] * nums[n-1])
        ans = max(ans, -M * nums[1] * nums[n-1])

        # Also consider replacing an element while keeping
        # the other three original elements.
        ans = max(ans, nums[n-1] * nums[n-2] * nums[n-3])
        ans = max(ans, nums[0] * nums[1] * nums[n-1])

        return ans