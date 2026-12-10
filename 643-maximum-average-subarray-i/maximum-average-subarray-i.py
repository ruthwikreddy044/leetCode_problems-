class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sum=0
        for i in range(k):
            sum=sum+nums[i]
        maxi=sum
        for i in range(k,len(nums)):
            sum=sum+nums[i]-nums[i-k]
            maxi=max(sum,maxi)
        return(float(maxi/k))        
        