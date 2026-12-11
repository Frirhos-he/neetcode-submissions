class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l , r = 0, 1
        max_profit = 0
        left_price = prices[l]
        while r < len(prices):
            right_price = prices[r]
            if left_price > right_price:
                l = r
                left_price = prices[l]
            else:
                max_profit = max(max_profit, right_price - left_price)
            r += 1
        return max_profit