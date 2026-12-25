class Solution:
    def findAnagrams(self, s: str, p: str):

        if len(p) > len(s):
            return []

        res = []
        count1 = [0] * 26
        count2 = [0] * 26

        for i in range(len(p)):
            count1[ord(p[i]) - ord('a')] += 1
            count2[ord(s[i]) - ord('a')] += 1

        if count1 == count2:
            res.append(0)

        for i in range(len(p), len(s)):
            count2[ord(s[i]) - ord('a')] += 1
            count2[ord(s[i-len(p)]) - ord('a')] -= 1

            if count1 == count2:
                res.append(i-len(p)+1)

        return res