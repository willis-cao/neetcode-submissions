class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0] * n
        # dp[i] = the number of ways to decode s[:i + 1]

        # base cases
        if s[0] == "0":
            return 0
        dp[0] = 1
        if n <= 1:
            return dp[0]

        single_valid = int(s[1]) > 0
        pair_valid = 10 <= int(s[0:2]) <= 26
        if single_valid:
            dp[1] += dp[0]
        if pair_valid:
            dp[1] += dp[0]
        
        for i in range(2, n):
            single_valid = int(s[i]) > 0
            pair_valid = 10 <= int(s[i - 1:i + 1]) <= 26
            if single_valid:
                dp[i] += dp[i - 1]
            if pair_valid:
                dp[i] += dp[i - 2]


        return dp[n - 1]
