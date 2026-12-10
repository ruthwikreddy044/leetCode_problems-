# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        temp=head
        l=[]
        while temp:
            l.append(temp.val)
            temp=temp.next

        n=len(l)
    
        maxi=0
        for i in range(n):
            sum=l[i]+l[n-1-i] 
            maxi=max(maxi,sum)
        return maxi       
           
        