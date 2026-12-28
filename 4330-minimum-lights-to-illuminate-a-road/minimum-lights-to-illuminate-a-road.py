
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Mark existing bulb intervals
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        # Step 2: Greedily install additional bulbs
        ans = 0
        coverage = 0

        for i in range(n):
            coverage += diff[i]

            if coverage == 0:
                ans += 1

                # Place bulb at i + 1
                right = min(n - 1, i + 2)

                # New bulb illuminates current position
                coverage += 1

                # Remove its coverage after right
                diff[right + 1] -= 1

        return ans