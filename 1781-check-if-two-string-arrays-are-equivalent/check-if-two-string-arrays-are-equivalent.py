class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        w1=""
        w2=""
        for i in word1:
            w1+=i
        for i in word2:
            w2+=i

        return w1==w2        

        