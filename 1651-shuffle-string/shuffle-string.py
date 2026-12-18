class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        A=list(s)
        ans=[""]*len(s)
        for i in range(len(indices)):
            
            ans[indices[i]]=A[i]

        return "".join(ans)    

        