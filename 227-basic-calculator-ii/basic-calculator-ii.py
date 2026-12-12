class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        num = 0
        result = 0
        sign = "+"

        for i in range(len(s)):
            ch = s[i]
            if ch.isdigit():
                num = num * 10 + int(ch)

            if ch in "+-*/" or i == len(s) - 1:
                if sign == "+":
                    result = num
                    stack.append(str(result))
                elif sign == "-":
                    result = -num
                    stack.append(str(result))
                elif sign == "*":
                    a = int(stack.pop())
                    result = a * num
                    stack.append(str(result))
                elif sign == "/":
                    a = int(stack.pop())
                    result = int(a / num)
                    stack.append(str(result))

                sign = ch
                num = 0

        return sum(int(x) for x in stack)