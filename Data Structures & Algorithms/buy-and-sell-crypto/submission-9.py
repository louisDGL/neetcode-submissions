class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bestPrice = 0
        
        left = 0
        right = 0

        while right < len(prices):
            revenue = prices[right] - prices[left]

            bestPrice = max(bestPrice, revenue)

            if right + 1 < len(prices) and prices[right + 1] < prices[left]:
                left = right + 1
            right = right + 1
        
        return bestPrice