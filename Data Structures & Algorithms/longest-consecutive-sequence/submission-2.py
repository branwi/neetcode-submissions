class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        start = []
        for n in nums:
            if n - 1 not in numsSet:
                start.append(n)
        
        res = 0
        for n in start:
            count = 0
            while n in numsSet:
                count += 1
                n += 1
            res = max(res, count)
        return res
