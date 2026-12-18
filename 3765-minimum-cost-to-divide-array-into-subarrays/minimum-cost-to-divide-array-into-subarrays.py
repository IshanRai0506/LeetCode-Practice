
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        p = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        INF = float('inf')
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for m in range(1, n + 1):
            curr = [INF] * (n + 1)
            hull = []
            head = 0

            for i in range(m, n + 1):
                j = i - 1

                if prev[j] != INF:
                    line = (-c[j], prev[j])

                    while len(hull) - head >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]
                        m3, b3 = line

                        if (b2 - b1) * (m2 - m3) >= (b3 - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append(line)

                x = p[i] + k * m

                while head + 1 < len(hull):
                    y1 = hull[head][0] * x + hull[head][1]
                    y2 = hull[head + 1][0] * x + hull[head + 1][1]

                    if y2 <= y1:
                        head += 1
                    else:
                        break

                if head < len(hull):
                    curr[i] = x * c[i] + hull[head][0] * x + hull[head][1]

            ans = min(ans, curr[n])
            prev = curr

        return ans