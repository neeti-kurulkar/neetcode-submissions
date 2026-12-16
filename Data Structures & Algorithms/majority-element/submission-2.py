class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        m = len(nums) // 2

        counts = {}
        
        for num in nums:
            if num not in counts:
                counts[num] = 1
            else:
                counts[num] += 1
        
        for x, freq in counts.items():
            if freq > m:
                return x

        