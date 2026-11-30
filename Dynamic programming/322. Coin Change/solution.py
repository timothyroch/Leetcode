class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float("inf")]*(amount+1)
        dp[0] = 0

        for i in range(1, amount+1):
            for c in coins:
                k = i-c
                if k<0:
                    continue
                dp[i] = min(1+dp[k], dp[i])

        return dp[amount] if dp[amount]!=float("inf") else -1
