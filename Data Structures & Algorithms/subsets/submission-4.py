class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        for n in nums:
            new_sets = []
            for r in res:
                new_sets.append(r + [n])
            res += new_sets
        print(res)
        return res