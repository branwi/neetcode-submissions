class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0
        dp = [0] * len(nums)
        for i in range(len(nums)):
            jump = nums[i]
            curr = dp[i]

            if i + jump + 1 >= len(nums):
                return curr + 1

            for j in range(i + 1, i + jump + 1):
                if dp[j] == 0:
                    dp[j] = curr + 1
                