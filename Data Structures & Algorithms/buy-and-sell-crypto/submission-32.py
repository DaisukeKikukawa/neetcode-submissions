class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_value = 0

        for right in range(1,len(prices)):
            if min_price > prices[right]:
                min_price = prices[right]
            
            max_value = max(max_value,prices[right] - min_price)
        

        return max_value