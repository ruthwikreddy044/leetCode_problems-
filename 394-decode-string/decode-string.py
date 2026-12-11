class Solution:
    def decodeString(self, s: str) -> str:
        stack = list(s)
        A = ""
        i = 0
        while stack:
            if stack[-1] == "]":
                S = ""
                stack.pop()
                count = 1
                while count > 0:
                    i = stack.pop()
                    if i == "]":
                        count += 1
                        S = i + S
                    elif i == "[":
                        count -= 1
                        if count > 0:
                            S = i + S
                    else:
                        S = i + S
                num = ""
                while stack and stack[-1].isdigit():
                    num = stack.pop() + num
                A = self.decodeString(S) * (int(num) if num else 1) + A
            else:
                i = stack.pop()
                A = i + A
        return A