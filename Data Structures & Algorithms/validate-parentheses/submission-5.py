class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matches = {
            "]" : "[",
            "}" : "{",
            ")" : "(",
        }

        for c in s:

            if c in matches:
                if stack and stack[-1]==matches[c]:
                    stack.pop()
                else:
                    return False

            else:
                stack.append(c)
        
        if stack:
            return False
        else:
            return True