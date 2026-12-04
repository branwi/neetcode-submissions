class Solution:
    def integerBreak(self, n: int) -> int:
        if n == 2:
            return 1
        if n == 3:
            return 2
        if n == 4:
            return 4
        if n == 5:
            return 6
        rem = n % 3
        if rem == 0:
            return 3 ** (n // 3)
        elif rem == 1:
            return 3 ** ((n - 4) // 3) * 4
        elif rem == 2:
            return 3 ** ((n - 2) // 3) * 2