class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def inRange(target, bound1, bound2):
            if nums[bound1] <= target <= nums[bound2]:
                return True
            return False
        l = 0
        r = len(nums) - 1
        mid = (l + r) // 2
        while l < r and not inRange(target, l, mid) and not inRange(target, mid, r):
            if nums[mid] >= nums[l]:
                l = mid + 1
                mid = (l + r) // 2
            elif nums[r] > nums[mid]:
                r = mid - 1
                mid = (l + r) // 2
        
        if inRange(target, l, mid):
            while l < mid:
                mid2 = (l + mid) // 2
                if target == nums[mid2]:
                    return mid2
                elif target > nums[mid2]:
                    l = mid2 + 1
                elif target < nums[mid2]:
                    mid = mid2 - 1
            
        if inRange(target, mid, r):
            while mid < r:
                mid2 = (mid + r) // 2
                if target == nums[mid2]:
                    return mid2
                elif target > nums[mid2]:
                    mid = mid2 + 1
                elif target < nums[mid2]:
                    r = mid2 - 1
        if nums[mid] == target:
            return mid
        return -1 
