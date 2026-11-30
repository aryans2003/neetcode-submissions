class TimeMap:

    def __init__(self):
        # hashmap --> (timestamp, value) tuples
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # make a dict from each key to a list of (timestamp, value) pairs - ordered by timestamp
        # does not overwrite existing timestamps, keeps order of timestamp
        if key not in self.hashmap:
            self.hashmap[key] = []
        self.hashmap[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""
        
        timestamps = self.hashmap[key] # list of (timestamp, value)
        low, high = 0, len(timestamps) - 1
        res = ""

        while(low <= high):
            mid = low + (high - low) // 2
            prev_timestamp, value = timestamps[mid]
            if (prev_timestamp <= timestamp):
                res = value
                low = mid + 1
            else:
                high = mid - 1

        return res