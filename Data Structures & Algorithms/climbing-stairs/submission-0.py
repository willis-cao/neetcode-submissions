class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0] * (n + 1)
        # dp[i] is the number of ways to reach the ith step 
        # dp[0] is the zeroth step, dp[n] is the final step

        for i in range(n + 1):
            if i == 0 or i == 1:
                dp[i] = 1
            else:
                two_steps_prior = dp[i - 2]
                one_step_prior = dp[i - 1]
                dp[i] = two_steps_prior + one_step_prior
        
        return dp[n]
            
        

