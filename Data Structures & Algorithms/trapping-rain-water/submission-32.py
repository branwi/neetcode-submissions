class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        maxL, maxR = height[0], height[-1]
        total = 0
        while l < r:
            if maxL < maxR:
                total += maxL - height[l]
                l += 1
                maxL = max(maxL, height[l])
            else:
                total += maxR - height[r]
                r -= 1
                maxR = max(maxR, height[r])
        return total
