# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:

        if root==None:
            return []
        a=[root]
        z=[]
        X=True
        while a:
            ans=[]
        
            for i in range(len(a)):
                
                s=a.pop(0)
                ans.append(s.val)
                if s.left:
                    a.append(s.left)
                if s.right:
                    a.append(s.right)  
            if X:
                z.append(ans) 
                X=False
            elif X==False:
                ans.reverse()
                z.append(ans)   
                X=True  

                    
        return z             

        