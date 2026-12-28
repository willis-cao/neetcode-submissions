class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def expand(l: int, r: int) -> str:
            while l >= 0 and r < len(s) and s[l] == s[r]:
                nonlocal count
                count += 1
                l -= 1
                r += 1
            return s[l + 1:r]

        for i in range(len(s)):
            expand(i, i)
            if i < len(s) - 1:
                expand(i, i + 1)
        
        return count