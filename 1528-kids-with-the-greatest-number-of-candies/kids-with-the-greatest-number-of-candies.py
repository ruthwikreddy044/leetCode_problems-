class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:

        m=max(candies)
        e=extraCandies
        for i in range(len(candies)):
            if candies[i]+e >= m:
                candies[i]=True
            else:
                candies[i]=False
        return candies        


        