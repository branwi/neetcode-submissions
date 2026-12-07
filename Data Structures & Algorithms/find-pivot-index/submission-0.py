class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums)
        prefix = 0
        for i, n in enumerate(nums):
            if prefix == (total - n - prefix):
                return i
            prefix += n
        return -1