class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        while(low < high):
            print("Low", low)
            print("High", high)
            mid = low + (high - low) // 2
            print("Mid", mid)
            eating_rate = 0
            for pile in piles:
                eating_rate += math.ceil(pile / mid)
            print("eating rate finished", eating_rate)
            if eating_rate <= h:
                high = mid
            else:
                print("greater than h")
                low = mid + 1
        print("Stored low", low)
        return low
