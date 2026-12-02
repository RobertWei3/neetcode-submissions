class Solution:
    def isValid(self, s: str) -> bool:
        valid_stack = []

        mappings = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        for c in s:
            if c in mappings:
                if valid_stack and valid_stack[-1] == mappings[c]:
                    valid_stack.pop()
                else:
                    return False
            else:
                valid_stack.append(c)

        return True if not valid_stack else False
