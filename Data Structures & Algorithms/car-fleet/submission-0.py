class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        indexes = sorted(range(len(position)), key= lambda i: position[i],reverse=True)
        result = len(position)
        seconds = []
        for index in indexes:
            time_current = (target - position[index])/speed[index]
            if seconds and time_current <= seconds[-1]:
                result -=1
            else:
                seconds.append(time_current)
        return result