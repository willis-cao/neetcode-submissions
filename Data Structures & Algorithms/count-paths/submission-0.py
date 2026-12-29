class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # at the top left, there is 1 path to that square
        # to its right and bottom, there is still 1 path
        # at its bottom-right, there are 2 paths:
        # you can arrive from the top, or from the left.

        dp = [[0] * n for _ in range(m)] # m x n grid

        # base cases
        dp[0][0] = 1

        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                if i == 0 and j > 0: # first column, can only arrive from above
                    dp[i][j] = dp[i][j - 1]
                elif j == 0 and i > 0: # first row, can only arrive from left
                    dp[i][j] = dp[i - 1][j]
                else:
                    dp[i][j] = dp[i][j - 1] + dp[i - 1][j]
        
        return dp[m - 1][n - 1]