class TimeMap:

    def __init__(self):
        self.timemap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timemap[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        values = self.timemap[key]
        if not values: return ""
        l = 0
        r = len(values) - 1
        mid = (l + r) // 2
        while l < r:
            if values[mid][0] == timestamp:
                return values[mid][1]
            elif values[mid][0] > timestamp:
                r = mid - 1 
            else:
                l = mid + 1
            
            mid = (l + r) // 2
        
        if values[mid][0] > timestamp:
            return values[mid - 1][1] if mid > 0 else ""
        if values[mid][0] <= timestamp:
            return values[mid][1]
