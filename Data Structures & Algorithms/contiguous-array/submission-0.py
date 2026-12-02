class Solution:
    def findMaxLength(self, nums: List[int]) -> int:

        ones = zeroes = 0
        hashmap = {}
        res = 0

        for i in range(len(nums)):

            if nums[i]==0:
                zeroes+=1
            else:
                ones+=1

            if ones-zeroes not in hashmap:
                hashmap[ones-zeroes]=i

            if zeroes==ones:
                res=zeroes+ones
            else:
                index = hashmap[ones-zeroes]
                res = max(res,i-index)

        return res
