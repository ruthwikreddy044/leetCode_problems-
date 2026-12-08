class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
          
        b=[0]*3
        a=[]
        for i in nums:
             b[i]+=1
        c = 0
        for i in range(len(b)):
            if b[i]!=0:
                for j in range(b[i]):
                    nums[c]=i
                    c=c+1
                 
               
        