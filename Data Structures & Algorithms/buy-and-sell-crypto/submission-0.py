class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy, sell = 0, 1
        res = 0
        while sell < len(prices):
            if prices[sell] <= prices[buy]:
                buy = sell
                sell += 1
            else:
                profit = prices[sell] - prices[buy]
                res = max(res, profit)
                sell += 1
                
        return res

            
        