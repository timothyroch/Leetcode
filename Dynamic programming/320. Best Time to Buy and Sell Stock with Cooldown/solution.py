class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        # Recursive approach
        
        # def rec(i, state):
        #     if i >= len(prices):
        #         return 0

        #     if state == "canbuy":
        #         buyNow = rec(i+1, "hold")-prices[i]
        #         wait = rec(i+1, "canbuy")
        #         return max(buyNow, wait)
        #     elif state == "hold":
        #         sellNow = rec(i+1, "rest")+prices[i]
        #         wait = rec(i+1, "hold")
        #         return max(sellNow, wait)
        #     else:
        #         return rec(i+1, "canbuy")

            

        # return rec(0, "canbuy")

        if len(prices) <= 0:
            return 0


        canbuy = 0
        hold = -prices[0]
        rest = 0

        for i in range(1, len(prices)-1):

            r = max(hold+prices[i], rest)
            h = max(hold, canbuy-prices[i])
            cb = max(rest, canbuy)
            rest, hold, canbuy = r, h, cb

        return max(rest, hold+prices[-1])
