class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0] * 2 for _ in range(n)]
        # dp[i][0] is the max product of a subarray ending at i
        # dp[i][1] is the min product of a subarray ending at i

        # base case
        dp[0] = [nums[0], nums[0]]
        overall_maximum = dp[0][0]

        for i in range(1, n):
            dp[i][0] = max(nums[i], nums[i] * dp[i - 1][0], nums[i] * dp[i - 1][1])
            overall_maximum = max(overall_maximum, dp[i][0])
            dp[i][1] = min(nums[i], nums[i] * dp[i - 1][0], nums[i] * dp[i - 1][1])

        return overall_maximum