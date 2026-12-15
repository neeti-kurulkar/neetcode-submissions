class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:
        min_c = min(nums)
        max_c = max(nums)

        while min_c < max_c:
            mid = (min_c + max_c) // 2

            houses_robbed = 0
            i = 0

            while i < len(nums):
                if nums[i] <= mid:
                    houses_robbed += 1
                    i += 2
                else:
                    i += 1

            if houses_robbed >= k:
                max_c = mid
            else:
                min_c = mid + 1

        return min_c