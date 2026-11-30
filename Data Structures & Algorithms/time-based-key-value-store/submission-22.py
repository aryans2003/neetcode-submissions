class TimeMap:

    def __init__(self):
        self.dictt = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.dictt[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dictt:
            return ""
        result = ''
        values = self.dictt[key]
        low, high = 0, len(values) - 1
        while(low <= high):
            mid = low + (high - low) // 2
            prev_timestamp = values[mid][0]
            if prev_timestamp <= timestamp:
                result = values[mid][1]
                low = mid + 1
            else:
                high = mid - 1
        return result
