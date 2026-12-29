class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums) + 1
        if (s - 1) % 2 == 1: # odd total
            return False

        dp = [False] * (s + 1)
        # dp[x] = True if a sum of x is reachable from some combination of nums

        # base case
        dp[0] = True

        n = len(nums)
        for i in range(n):
            to_set_as_true = []
            for x in range(s + 1):
                if dp[x] and x + nums[i] < s + 1:
                    to_set_as_true.append(x + nums[i])
            for xt in to_set_as_true:
                dp[xt] = True
            dp[nums[i]] = True
        
        return dp[sum(nums) // 2]
