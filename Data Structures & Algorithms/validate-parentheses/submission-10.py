class Solution:
    def isValid(self, s: str) -> bool:
        def eq(x, y):
            d = {"(":")", 
                "{":"}",
                "[":"]"
                }
            return d[x]==y

        stack = []
        opening = ['(', '[', '{']
        for e in s:
            
            if e not in opening and not stack:
                return False

            if stack and eq(stack[-1], e):
                stack.pop()
            elif e not in opening:
                return False
            else:
                stack.append(e)
        return not stack