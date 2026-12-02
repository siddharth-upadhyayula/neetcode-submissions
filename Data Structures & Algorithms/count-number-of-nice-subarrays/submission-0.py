class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:

        odd = 0
        count = 0
        hashmap = {0:1}

        for i in range(len(nums)):

            if nums[i]%2==1:
                odd+=1

            count+=hashmap.get(odd-k,0)
            hashmap[odd] = hashmap.get(odd,0)+1
            

        return count



