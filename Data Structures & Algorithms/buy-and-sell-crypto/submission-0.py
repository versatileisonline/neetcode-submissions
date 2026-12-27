class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        current_lowest = prices[0]
        best = 0
        # [7,1,5,3,6,4]
        for price in prices:
            if current_lowest > price:
                current_lowest = price
            total = price - current_lowest
            if total > best:
                best = total
        return best
