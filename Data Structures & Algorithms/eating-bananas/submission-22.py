class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        while (low <= high):
            print("Low", low)
            print("High", high)
            mid = low + (high - low) // 2
            print("Mid", mid)
            eating_rate = 0
            for pile in piles:
                eating_rate += math.ceil(pile / mid)
            print("Eating rate", eating_rate)
            if eating_rate <= h:
                print("Goes to high")
                high = mid - 1
            else:
                print("Goes to low")
                low = mid + 1
        return low