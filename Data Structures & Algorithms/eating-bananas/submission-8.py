class Solution:
    def is_feasable(self, piles: List[int], rate:int, threshold: int):
        hours = 0
        for pile in piles:
            margin = 1 if pile % rate else 0
            pile_hour = pile // rate + margin
            hours+= pile_hour
        if hours > threshold:
            return False
        return True

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        min_rate = 1
        max_rate = max(piles)
        
        while min_rate < max_rate:
            half_rate = (max_rate - min_rate) // 2 + min_rate
            feasable =  self.is_feasable(piles, half_rate, h)
            if feasable:
                max_rate = half_rate
            else:
                min_rate = half_rate + 1
        return  max_rate 
