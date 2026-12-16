
class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        envelopes.sort(key=lambda x: (x[0], -x[1]))

        n = len(envelopes)

        if n == 0:
            return 0

        heights = [envelopes[i][1] for i in range(n)]

        dp = [1] * n

        for i in range(1, n):
            for j in range(i):
                if heights[i] > heights[j]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)