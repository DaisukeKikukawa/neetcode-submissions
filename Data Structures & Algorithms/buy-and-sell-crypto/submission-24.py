class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_value = 0
        right = 1

        while right < len(prices):
            if min_price > prices[right]:
                min_price = prices[right]

            max_value = max(max_value, prices[right] - min_price)

            right += 1

        return max_value