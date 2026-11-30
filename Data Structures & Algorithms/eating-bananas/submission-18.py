class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        while(low < high):
            print(low)
            print(high)
            mid = low + (high - low) // 2
            eating_rate = 0
            for pile in piles:
                eating_rate += math.ceil(pile / mid)
            if eating_rate <= h:
                print("less than eq to")
                # it is a possible eating rate
                # you can search for a higher one
                high = mid
            else:
                print("greater")
                low = mid + 1
        return low