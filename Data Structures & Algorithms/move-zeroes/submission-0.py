class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        new_idx = 0

        for num in nums:
            if num != 0:
                nums[new_idx] = num
                new_idx += 1 
        
        for i in range(new_idx, len(nums)):
            nums[i] = 0

        