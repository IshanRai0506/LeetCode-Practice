
class Solution:
    def findFarmland(self, land):
        m, n = len(land), len(land[0])
        ans = []

        for r in range(m):
            for c in range(n):

                if land[r][c] == 1:
                    r2, c2 = r, c

                    # Find bottom row
                    while r2 + 1 < m and land[r2 + 1][c] == 1:
                        r2 += 1

                    # Find rightmost column
                    while c2 + 1 < n and land[r][c2 + 1] == 1:
                        c2 += 1

                    ans.append([r, c, r2, c2])

                    # Mark visited farmland as 0
                    for i in range(r, r2 + 1):
                        for j in range(c, c2 + 1):
                            land[i][j] = 0

        return ans