class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        add = nums[0]
        subtract = 0

        for i in range(1, len(nums)):
            new_add = max(add, subtract + nums[i])
            new_subtract = max(subtract, add - nums[i])

            add = new_add
            subtract = new_subtract
        
        return add
