class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = amount
        dp = [float('inf')] * (n + 1)
        # dp[i] is the fewest number of coins needed to make up i

        # base case
        dp[0] = 0

        for i in range(n + 1):
            for c in coins:
                if (i - c) >= 0:
                    num_coins = dp[i - c] + 1
                    if num_coins < dp[i]:
                        dp[i] = num_coins
        
        if dp[n] == float('inf'):
                dp[n] = -1
        return dp[n]


