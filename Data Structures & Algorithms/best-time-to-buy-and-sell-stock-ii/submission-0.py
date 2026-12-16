class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # answer is the sum of all positive differences
        profit = 0

        for i in range(1, len(prices)):
            if prices[i] - prices[i-1] >= 0:
                profit += (prices[i] - prices[i-1])
        
        return profit

        