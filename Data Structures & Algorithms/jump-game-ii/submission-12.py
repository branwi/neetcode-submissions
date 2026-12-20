class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        end = 0        # last index reachable with `jumps` jumps
        farthest = 0   # last index reachable with one more
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == end:
                jumps += 1
                end = farthest
        return jumps