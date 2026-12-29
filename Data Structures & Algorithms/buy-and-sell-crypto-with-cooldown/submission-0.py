class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        s = 3 # states
        dp = [[0] * s for _ in range(n)]
        # dp[i][s] represents the maxProfit at day i ending in state s
        # H - hold (next day can sell)
        # S - sold (next day must rest)
        # R - rest (next day can buy)
        #   H S R
        # [[0 0 0],
        #  [0 0 0],
        #  [0 0 0],
        #  [0 0 0]]

        # base case
        dp[0] = [-1 * prices[0], 0, 0]

        for i in range(1, n):
            # H -> H, we didn’t sell
            # H -> S, we sold a stock on the day of S
            # H -> R is impossible

            # S -> H is impossible because of cooldown
            # S -> S is impossible
            # S -> R means we sold a stock on the day of S? it’s weird because this doesn’t tell us anything about the day of R

            # R -> H means we bought a stock on the day of H
            # R -> S is impossible since we didn’t get a window to buy
            # R -> R means we didn’t buy anything

            dp[i][0] = max(dp[i - 1][0], dp[i - 1][2] - prices[i])
            dp[i][1] = dp[i - 1][0] + prices[i]
            dp[i][2] = max(dp[i - 1][1], dp[i - 1][2])
                    
        return max(dp[n - 1])
