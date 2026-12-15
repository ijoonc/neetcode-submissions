class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1: return 0

        result = 0
        minimum = prices[0]
        for i in range(1, len(prices)):
            if prices[i] - minimum > result:
                result = prices[i] - minimum
            
            if prices[i] < minimum:
                minimum = prices[i]

        return result
