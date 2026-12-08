class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        count = defaultdict(int)
        for n in nums:
            count[n] += 1
        
        return sorted(nums,key=lambda x: (count[x], -x))