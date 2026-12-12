class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        for i in range(len(s)):
            count += 1
            l = i - 1
            r = i + 1
            
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1

        #two middle
        for i in range(1, len(s)):
            if s[i] == s[i- 1]:
                count += 1
                l = i - 2
                r = i + 1

                while l >= 0 and r < len(s) and s[l] == s[r]:
                    count += 1
                    l -= 1
                    r += 1
        
        return count
