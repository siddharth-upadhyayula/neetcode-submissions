class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        prefix = {0:1}
        currentsum=0
        count=0

        for i in range(len(nums)):
            currentsum+=nums[i]
            rem = currentsum % k

            if rem in prefix:
                count += prefix[rem]
                prefix[rem] += 1
            else:
                prefix[rem] = 1

        return count