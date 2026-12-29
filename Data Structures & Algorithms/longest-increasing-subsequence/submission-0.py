class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n
        # dp[i] is the lengthOfLIS that uses and ends at index i

        # base case
        dp[0] = 1
        longest_length = 1

        for i in range(1, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
                        longest_length = max(longest_length, dp[i])
        
        return longest_length
