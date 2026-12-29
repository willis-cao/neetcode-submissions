class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1 = len(text1)
        n2 = len(text2)
        dp = [[0] * (n2 + 1) for _ in range(n1 + 1)]
        # dp[i][j] is the length of the LCS for text1[:i] and text2[:j]

        # base cases
        dp[0][0] = 0

        for i in range(n1 + 1):
            for j in range(n2 + 1):
                above = left = 0
                if i > 0:
                    above = dp[i - 1][j]
                if j > 0:
                    left = dp[i][j - 1]
                if 0 < i and 0 < j and text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(above, left)
        
        return dp[n1][n2]