class Solution:
    def minAvailableDuration(self, slots1: List[List[int]], slots2: List[List[int]], duration: int) -> List[int]:
        slots1.sort()
        slots2.sort()
        i = j = 0
        while i < len(slots1) and j < len(slots2):
            start1 = slots1[i][0]
            end1 = slots1[i][1]
            start2 = slots2[j][0]
            end2 = slots2[j][1]

            gap = min(end1, end2) - max(start1, start2)
            if gap >= duration:
                return [max(start1, start2), max(start1, start2) + duration]
            else:
                if end2 > end1:
                    i += 1
                else:
                    j += 1
        return []