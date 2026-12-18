class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        memo = {}
        def dp(amount):
            if amount in memo:
                return memo[amount]
            
            minCount = float("inf")
            for c in coins:
                if c > amount:
                    break
                minCount = min(minCount, dp(amount - c))
            
            memo[amount] = minCount + 1
            return minCount + 1
        
        for c in coins:
            memo[c] = 1
        
        if dp(amount) != float("inf"):
            return dp(amount)
        return -1