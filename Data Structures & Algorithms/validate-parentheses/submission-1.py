class Solution:
    def isValid(self, s: str) -> bool:
        dictionary = {
            ')':'(',
            '}':'{',
            ']':'['
        }
        stack = []
        for character in s:
            if character in dictionary.values():
                stack.append(character)
            else:
                if not stack or stack[-1] != dictionary[character]:
                    return False
                else:
                    stack.pop(-1)
        return False if len(stack) > 0 else True
