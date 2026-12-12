class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        a={}
        for i in nums:
            if i not in a:
                a[i]=1
            else:
                a[i]+=1

        l=[]
        for i in range(k):
            m=max(a,key=a.get)  # l.sort(key=lamda x:a[x],reverse=True)
              
            l.append(m)
            del a[m]      
        return l           
        