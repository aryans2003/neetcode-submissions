class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        sorted_piles = sorted(piles)

        lower, upper = 1, max(piles)

        while(lower <= upper):
            mid = lower + (upper - lower) // 2
            eating_hours = 0
            for pile in piles:
                eating_hours += math.ceil(pile / mid)
            if(eating_hours <= h):
                upper = mid - 1
            else:
                lower = mid + 1
        return lower
            
            

