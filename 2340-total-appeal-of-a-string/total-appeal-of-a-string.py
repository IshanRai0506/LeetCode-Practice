
class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        total = 0
        n = len(s)

        for i, ch in enumerate(s):
            index = ord(ch) - ord('a')

            total += (i - last[index]) * (n - i)

            last[index] = i

        return total