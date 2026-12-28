class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        return  max(self.rob_one(nums[1:]), self.rob_one(nums[:-1]))

    def rob_one(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * n
        # dp[i] is the maximum amount of money you can rob from the first i - 1 houses
        
        # base cases
        dp[0] = nums[0]
        if n == 1:
            return dp[0]
        dp[1] = max(nums[0], nums[1])
        if n == 2:
            return dp[1]

        for i in range(2, n):
            dp[i] = max(dp[i - 2] + nums[i], dp[i - 1])
        
        return dp[n - 1]