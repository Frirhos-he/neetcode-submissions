from functools import reduce
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counts = {}
        left = 0
        for element in s1:
            counts[element] = counts.get(element,0) + 1
        
        for right in range(len(s2)):
            curr_element = s2[right]
            if curr_element not in counts:
                while left != right:
                    counts[s2[left]] += 1
                    left+=1
                left = right = right + 1
            elif curr_element in counts:
                if counts[curr_element] < 1:
                    while counts[curr_element] < 1:
                        counts[s2[left]]+=1
                        left+=1
                    counts[curr_element] -= 1
                else:
                    counts[curr_element] -= 1
                    max_value = reduce(lambda acc, x: acc +x , counts.values())
                    if max_value == 0:
                        return True
        return False

