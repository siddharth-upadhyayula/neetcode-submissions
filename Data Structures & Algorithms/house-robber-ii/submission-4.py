class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        def rob_linear(houses: List[int]) -> int:
            m = len(houses)
            if m == 1:
                return houses[0]
            dp = [0] * m
            dp[0] = houses[0]
            dp[1] = max(houses[0], houses[1])
            for i in range(2, m):
                trial = dp[i-1]
                skip = houses[i] + dp[i-2]
                dp[i] = max(trial, skip)
            return dp[-1]

        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))