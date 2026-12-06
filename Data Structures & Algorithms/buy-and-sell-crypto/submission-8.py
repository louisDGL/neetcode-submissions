class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buyingPrice = prices[0]
        bestDeal = 0

        for actualPrice in prices:
            buyingPrice = min (buyingPrice, actualPrice)
            bestDeal = max(bestDeal, actualPrice - buyingPrice)
        
        return bestDeal