class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""
        maxL = 0
        maxS = ""
        for i in range(len(s)):
            #even
            l = r = i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            if r - l - 1 > maxL:
                maxL = r - l - 1
                maxS = s[l + 1:r]
            #odd
            l = i
            r = i + 1
            
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            
            if r - l - 1 > maxL:
                maxL = r - l - 1
                maxS = s[l + 1:r]
        return maxS