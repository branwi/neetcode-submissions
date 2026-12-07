class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        count = []
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            goal = 0 - nums[i]
            if nums[i] > 0:
                return count
            l = i + 1
            r = len(nums) - 1

            while l < r:
                if nums[l] + nums[r] == goal:
                    count.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                elif nums[l] + nums[r] > goal:
                    r -= 1
                else:
                    l += 1
        return count
            
