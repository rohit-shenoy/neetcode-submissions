class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
    
        closeToOpen = {')':'(','}':'{', ']':'['}
        stack = [] # push opening, pop when closing

        for c in s:
            if c in closeToOpen.values():
                stack.append(c)
            else:
                # closing
                if not stack:
                    return False
                if closeToOpen[c] != stack.pop():
                    return False
        return len(stack) == 0
