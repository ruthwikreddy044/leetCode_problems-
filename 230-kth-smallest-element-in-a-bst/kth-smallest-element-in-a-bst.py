# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorder(self,root,a):
        if root==None:
            return None
        self.inorder(root.left,a)
        a.append(root.val)
        self.inorder(root.right,a)
        return a    
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        a=[]
        self.inorder(root,a)
        print(a)
        return a[k-1]
        