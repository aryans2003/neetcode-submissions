class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0
        for i in range(1, len(prices)):
            curr_price = prices[i]
            curr_profit = curr_price - min_price
            max_profit = max(max_profit, curr_profit)
            min_price = min(min_price, curr_price)
        return max_profit