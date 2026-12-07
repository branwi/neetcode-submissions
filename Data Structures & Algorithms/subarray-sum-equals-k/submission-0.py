class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = {}
        total = sum(nums)
        p = 0
        res = 0
        for n in nums:
            p += n
            if p == k:
                res += 1
            if p - k in prefix:
                res += prefix[p - k]
            prefix[p] = prefix.get(p, 0) + 1
        return res
