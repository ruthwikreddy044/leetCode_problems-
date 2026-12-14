class Solution:
    def validStrings(self, n: int) -> List[str]:
        s=""
        a=[]
        
        def generate(n,s):
            if len(s)==n:
                a.append(s)                                
                return
            if len(s)==0 or s[-1]=="1":
                 generate(n,s+"0")
            generate(n,s+"1")   
        generate(n,s) 
        return a 

          

            


        