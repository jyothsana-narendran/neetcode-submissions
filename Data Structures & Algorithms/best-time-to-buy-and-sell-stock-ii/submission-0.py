class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #find the various points in which it is strictly increasing 
        l = 0
        r = 0
        max_profit = 0
        while r < len(prices) - 1:
            if prices[r] > prices[r + 1]:
                max_profit += prices[r] - prices[l]
                r += 1
                l = r
            elif prices[r] <= prices[r + 1]:
                r += 1
        if prices[l] < prices[len(prices) - 1]:
            max_profit += prices[len(prices) - 1] - prices[l]
        return max_profit

            


        