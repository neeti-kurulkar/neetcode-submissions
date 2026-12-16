class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheapest = float('inf')
        best_profit = 0

        for price in prices:
            cheapest = min(cheapest, price)
            best_profit = max(best_profit, price - cheapest)
        
        return best_profit