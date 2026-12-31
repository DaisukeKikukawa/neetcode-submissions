class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price_index = 0
        max_profit = 0

        for current_day in range(1,len(prices)):
            if prices[min_price_index] > prices[current_day]:
                min_price_index = current_day
            else:
                profit = prices[current_day] - prices[min_price_index]
                max_profit = max(max_profit, profit)
        
        return max_profit