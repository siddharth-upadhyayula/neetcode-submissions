class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = curr = 0
        prefixSum = {0:1}

        for i in range(len(nums)):
            curr+=nums[i]

            res+=prefixSum.get(curr-k, 0)
            prefixSum[curr] = prefixSum.get(curr, 0) + 1

        return res