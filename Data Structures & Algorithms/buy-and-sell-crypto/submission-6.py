class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        max_profit = 0
        min_buy = prices[0]
        while l < len(prices):
            print("Before, l:", l)
            print("Before, max_profit:", max_profit)
            print("Before, min_buy:", min_buy)
            min_buy = min(prices[l], min_buy)
            max_profit = max(max_profit, prices[l] - min_buy)
            print("After, l:", l)
            print("After, max_profit:", max_profit)
            print("After, min_buy:", min_buy)
            l += 1
        return max_profit