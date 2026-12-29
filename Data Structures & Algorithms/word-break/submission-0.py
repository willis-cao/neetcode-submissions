class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [False] * n
        # dp[i] is True if s[:i + 1] can be segmented into words

        for i in range(n):
            max_len_word = i + 1
            for j in range(0, max_len_word):
                if s[i - j:i + 1] in wordDict:
                    if i - j == 0 or dp[i - j - 1]:
                        dp[i] = True
                        break
        
        return dp[n - 1]