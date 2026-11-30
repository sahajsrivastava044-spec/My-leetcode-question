class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minPrice=float('inf')
        maxProfit=0
        for price in prices:
            if price<minPrice:
                minPrice=price
            elif price-minPrice>maxProfit:
                maxProfit=price-minPrice
        return maxProfit