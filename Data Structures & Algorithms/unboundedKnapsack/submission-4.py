class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        items = defaultdict(int)
        for i in range(len(profit)):
            items[weight[i]] = max(items[weight[i]], profit[i])

        memo = defaultdict(int)
        for i in range(1, capacity + 1):
            memo[i] = max(memo[i], items[i])
            for j in range(len(profit)):
                if i > weight[j]:
                    memo[i] = max(memo[i], memo[i - weight[j]] + memo[weight[j]])
        return memo[capacity]