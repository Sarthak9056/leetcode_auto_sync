class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        min_price = float('inf')
        for i in prices:
            min_price = min(min_price, i)
            profit = max(profit, i-min_price)
        return profit