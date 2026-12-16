class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best_sum_till_here = best_sum = nums[0]

        for i in range(1, len(nums)):
            best_sum_till_here = max(nums[i], best_sum_till_here + nums[i])
            best_sum = max(best_sum_till_here, best_sum)
        
        return best_sum
        