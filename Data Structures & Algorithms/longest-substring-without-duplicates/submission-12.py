class Solution:
    def discard_previous_value(self, unique_chars : set, s: str, index: int, target: int) -> int:

        while s[index] != target:
            unique_chars.remove(s[index])
            index += 1
        return index

    def lengthOfLongestSubstring(self, s: str) -> int:
        unique_chars = set()
        l , r = 0, 0
        max_substring = 0
        while r < len(s):
            right_char = s[r]
            if right_char in unique_chars:

                l = self.discard_previous_value(unique_chars, s,l,right_char)
                l += 1
            else:
                unique_chars.add(right_char)
            max_substring = max(max_substring, len(unique_chars))
            r += 1
        return max_substring


