class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_product = min_product = best = nums[0]

        for x in nums[1:]:
            if x<0:
                max_product, min_product = min_product, max_product
            
            max_product = max(x, x*max_product)
            min_product = min(x, x*min_product)
        
            best = max(max_product, best)

        return best        