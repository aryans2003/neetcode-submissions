class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        while(low <= high):
            mid = low + (high - low) // 2
            eating_rate = 0
            for pile in piles:
                eating_rate += math.ceil(pile / mid)
            if eating_rate <= h:
                high = mid - 1
            else:
                low = mid + 1
        return low
            
