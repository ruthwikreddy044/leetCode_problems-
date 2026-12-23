# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        slow,fast=head,head
        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
        curr=slow.next
        slow.next=None
        pre=None
        while curr:
            nex=curr.next
            curr.next=pre
            pre=curr
            curr=nex
        head2=pre
        head1=head
        while head2:
            n1,n2=head1.next,head2.next
            head1.next=head2
            head2.next=n1
            head1=n1
            head2=n2
        return head
        