class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        discounts = []
        for i in range(len(prices)-1):
            d = 0
            for j in range(i+1, len(prices)):
                if prices[i] >= prices[j]:
                    d = prices[i] - prices[j]
                    break
                else:
                    d = prices[i]
                
            
            discounts.append(d)
        
        discounts.append(prices[len(prices)-1])
        
        return discounts

