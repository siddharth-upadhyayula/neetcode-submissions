class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        max_prod = nums[0] 
        min_prod = nums[0]
        result = nums[0] 

        for i in range(1, len(nums)):
            positiveproduct = max(nums[i], nums[i] * max_prod, nums[i] * min_prod)
            negativeproduct = min(nums[i], nums[i] * max_prod, nums[i] * min_prod)

            max_prod = positiveproduct
            min_prod = negativeproduct

            result = max(result, max_prod)

        return result