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

        l = list(s)
        stack = []
        for e in s:
            if not stack:
                stack.append(e)
            else:
                if eq(stack[-1], e):
                    stack.pop()
                else:
                    stack.append(e)
            print(stack)
        if stack:
            return False
        else:
            return True