class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0 
        max_s = 0
        count = {}
        result = 0
        for right in range(len(s)): 
            char = s[right]
            count[char] = count.get(char, 0) + 1

            max_s = max(max_s, count[char])
            if (right - left + 1) - max_s > k:
                count[s[left]] = count[s[left]] - 1
                left += 1
            result = max(result, right - left + 1)
        return result