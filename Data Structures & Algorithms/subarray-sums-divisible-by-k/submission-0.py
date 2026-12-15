class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        remainders = {0: 1}
        prefix_sum, valid_subarrays = 0, 0
        for x in nums:
            prefix_sum += x
            r = prefix_sum % k
            valid_subarrays += remainders.get(r, 0)
            remainders[r] = remainders.get(r, 0) + 1
        return valid_subarrays

        