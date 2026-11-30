class TimeMap:

    def __init__(self):
        self.hashmap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashmap[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""
        result = ""
        values = self.hashmap[key]
        print(values)
        low, high = 0, len(values) - 1
        while(low <= high):
            mid = low + (high - low) // 2
            prev_timestamp = values[mid][0] # get timestamp, idx 0 of the list at 'mid' key
            if prev_timestamp <= timestamp:
                # valid timestamp
                # set to result
                result = values[mid][1] # accessing value at idx 1 this time
                low = mid + 1 # keep going higher
            else:
                high = mid - 1
        return result
