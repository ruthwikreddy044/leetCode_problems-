class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        a=[]
        for i in range(len(nums)):
            count=0
            for j in range(len(nums)):
                if j!=i and nums[j] < nums[i]:
                    count = count+1

            a.append(count)
        return a            


        