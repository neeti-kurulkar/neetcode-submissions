class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2 != 0:
            return False
        
        half_sum = total // 2
        n = len(nums)

        # can a subset_sum of s be achieved by the combination of i numbers?
        # check from 0 to half sum
        dp = [[False]*(half_sum + 1) for _ in range(n+1)]

        for i in range(n + 1):
            dp[i][0] = True
        
        for i in range(1, n+1):
            current = nums[i-1]
            for subset_sum in range(half_sum + 1):
                dp[i][subset_sum] = dp[i-1][subset_sum] # exclude the number
                if current <= subset_sum and dp[i-1][subset_sum - current]:
                    # dp[i-1][subset_sum - current] means: without current, can the rest of the numbers make the remainder? e.g. for subset_sum = 5, if current value is 2, this checks without 2, can the rest of the numbers make up (5-2) = 3?
                    dp[i][subset_sum] = True
        
        return dp[n][half_sum]


        
        