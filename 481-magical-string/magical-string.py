class Solution:
    def magicalString(self, n: int) -> int:
        if n <= 0:
            return 0
        s = [1, 2, 2]
        i = 2
        j = 1
        while len(s) < n:
            for _ in range(s[i]):
                s.append(j)
            j = 2 if j == 1 else 1
            i += 1
        return s[:n].count(1)