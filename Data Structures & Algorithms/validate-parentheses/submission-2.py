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
        l = list(s)
        for i in range(len(s)):
            if not stack:
                stack.append(l[i])
            else:
                se = stack.pop()
                if eq(se, l[i]):
                    continue
                else:
                    stack.append(se)
                    stack.append(l[i])
            print(f"stack={stack}")
            print(f"l={l}")
        
        if stack:
            return False
        else:
            return True