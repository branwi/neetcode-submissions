class Solution:
    def minAvailableDuration(self, slots1: List[List[int]], slots2: List[List[int]], duration: int) -> List[int]:
        slots1.sort()
        slots2.sort()
        time = defaultdict(int)
        end = 0
        min1 = 0
        min2 = 0
        for slot in slots1:
            min1 = max(min1, slot[1])
            for t in range(slot[0], slot[1]):
                time[t] += 1
        for slot in slots2:
            min2 = max(min2, slot[1])
            for t in range(slot[0], slot[1]):
                time[t] += 1
        end = min(min1, min2)
        p = slots1[0][0]
        while p < end:
            if p in time:
                count = 0
                while time[p] == 2:
                    count += 1
                    p += 1
                    if count == duration:
                        return [p - duration, p]
            p += 1
                
        return []