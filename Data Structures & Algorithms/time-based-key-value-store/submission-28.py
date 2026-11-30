class TimeMap:

    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timemap:
            self.timemap[key] = [[timestamp, value]]
        else:
            self.timemap[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.timemap:
            return ""
        output = ""
        low, high = 0, len(self.timemap[key]) - 1
        while low <= high:
            mid = low + (high - low) // 2
            timestamp_prev = self.timemap[key][mid][0]
            if timestamp_prev <= timestamp:
                output = self.timemap[key][mid][1]
                # try to find a larger timestamp
                low = mid + 1
            else:
                high = mid - 1
        return output
        