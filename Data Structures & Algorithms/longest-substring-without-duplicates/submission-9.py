class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        start = 0
        ans = 0
        for i, c in enumerate(s):
            if c in last:
                start = max(start, last[c] + 1)
            last[c] = i
            ans = max(ans, i + 1 - start)
        return ans
                
                
