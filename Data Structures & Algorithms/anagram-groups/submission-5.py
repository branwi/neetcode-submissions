class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for s in strs:
            chars = tuple(sorted(s))
            anagrams[chars].append(s)
        
        return list(anagrams.values())
        