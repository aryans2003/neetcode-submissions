class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0 # set max profit to 0
        min_buy = prices[0] # set the min buy price equal to first elem

        for price in prices: # loop thru all prices
            # the max profit is either the maximum stored profit, 
            # or the price you can get from buying at the current price and selling at the minimum buy value
            max_profit = max(max_profit, price - min_buy)
            # the minimum buy value is THEN calculated as the minimum of the prior min buy or the current price
            min_buy = min(min_buy, price)
        
        return max_profit


