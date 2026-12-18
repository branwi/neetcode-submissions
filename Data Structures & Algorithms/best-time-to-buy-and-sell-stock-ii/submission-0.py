class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr = prices[0]
        total = 0
        for p in prices[1:]:
            if curr < p:
                total += p - curr
            curr = p
        return total


