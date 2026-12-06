class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        maxfreq = -1
        k_count = nums.count(k)
        for n in range(1, 51):
            if n == k:
                continue
            count = 0
            for i in range(len(nums)):
                if nums[i] == k:
                    maxfreq = max(maxfreq,count)
                    count -= 1
                    if count < 0:
                        count = 0
                if nums[i] == n:
                    count += 1
            maxfreq = max(maxfreq, count)
        return k_count + maxfreq
                