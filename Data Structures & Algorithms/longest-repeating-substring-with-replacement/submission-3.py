class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        counts = {}
        max_freq = 0
        result = 0
        for right in range(len(s)):
            current_char = s[right]
            counts[current_char] = counts.get(current_char,0) + 1
            window_size = right - left + 1
            max_freq = max(max_freq, counts[current_char])
            if window_size-max_freq > k:
                counts[s[left]] = counts[s[left]] -1
                left+=1
                max_freq = max(counts.values())
            result = max(result,right - left + 1)
        return result