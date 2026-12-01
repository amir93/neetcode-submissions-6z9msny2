class Solution:
    def isValid(self, s: str) -> bool:
        def eq(x, y):
            if x=="(" and y==")":
                return True
            elif (x=="{" and y=="}"):
                return True
            elif (x=="[" and y=="]"):
                return True
            else:
                return False

        stack = []
        opening = ['(', '[', '{']
        for e in s:
            if not stack:
                if e not in opening:
                    return False
                else:
                    stack.append(e)
            else:
                if eq(stack[-1], e):
                    stack.pop()
                elif e not in opening:
                    return False
                else:
                    stack.append(e)
        if stack:
            return False
        else:
            return True