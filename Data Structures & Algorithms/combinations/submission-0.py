class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        def helper(start, k):
            if k == 0:
                return [[]]
            combos = []
            for i in range(start, n - k + 2):
                for rest in helper(i + 1, k - 1):
                    combos.append([i] + rest)
            return combos
        
        return helper(1, k)
        

        