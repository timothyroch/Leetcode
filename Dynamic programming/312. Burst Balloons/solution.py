class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        
        # Brute-force
        
        # def rec(narr):
        #     if len(narr)==0:
        #         return 1
        #     if len(narr)==1:
        #         return narr[0]

        #     poss = []
        #     l, r = 0, 0

        #     for i in range(len(narr)):
        #         if i<1:
        #             l = 1
        #         else:
        #             l = narr[i-1]
        #         if i==(len(narr)-1):
        #             r=1
        #         else:
        #             r = narr[i+1]

        #         poss.append(l*r*narr[i] + rec(narr[0:i]+narr[i+1:]))

        #     return max(poss)
        
        # return rec(nums)

        n = len(nums)
        nums = [1]+nums+[1]
        dp = [[0]*(n+2) for _ in range(n+2)]

        for l in range(n, 0, -1):
            for r in range(l, n+1):
                for i in range(l, r+1):
                    coins = nums[l-1] * nums[i] * nums[r+1]
                    coins += dp[l][i-1]+dp[i+1][r]
                    dp[l][r] = max(dp[l][r], coins)

        return dp[1][n]
