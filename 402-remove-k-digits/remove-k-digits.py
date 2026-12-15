
class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []

        for i in num:
            while stack and k > 0 and stack[-1] > int(i):
                stack.pop()
                k -= 1

            stack.append(int(i))

        while k > 0 and stack:
            stack.pop()
            k -= 1

        a = ""

        for i in stack:
            a += str(i)

        i = 0
        while i < len(a) and a[i] == "0":
            i += 1

        a = a[i:]

        if len(a) == 0:
            return "0"

        return a