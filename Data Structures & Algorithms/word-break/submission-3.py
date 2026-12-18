class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}
        def dfs(s):
            if s in memo:
                return memo[s]
            if not s:
                return True
            for w in wordDict:
                if s.startswith(w):
                    if dfs(s[len(w):]):
                        return True
            memo[s] = False
            return False
        
        return dfs(s)

