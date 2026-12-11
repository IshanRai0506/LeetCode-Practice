class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        prefix = [-1] * (n + 1)
        suffix = [-1] * (n + 1)

        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                break

            prefix[i + 1] = j
            j += 1

        suffix[n] = m
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            suffix[i] = j
            j -= 1

        for i in range(n):
            if prefix[i] != -1 or i == 0:
                if suffix[i + 1] != -1:
                    left = prefix[i]
                    right = suffix[i + 1]

                    if left + 1 < right:
                        return True

        return False