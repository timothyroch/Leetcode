class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        dp = [[] for _ in range(target+1)]
        dp[0].append([])

        for n in candidates:
            for i in range(n, target+1):
                for comb in dp[i-n]:
                    nc = comb+[n]
                    dp[i].append(nc)
        return dp[target]
