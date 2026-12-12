# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        """
        :type head: Optional[ListNode]
        :type left: int
        :type right: int
        :rtype: Optional[ListNode]
        """

        if head == None:
            return head
        dummy = ListNode(0)
        dummy.next = head     # Dummy helps when head itself changes
        prev = dummy
        for i in range(left - 1):   # Move prev to the node before left position
            prev = prev.next
        curr = prev.next    # First node of the reversing part
        for i in range(right - left):        # Move remaining nodes before curr
            nxt = curr.next       # Store next node
            curr.next = nxt.next  # Skip nxt and connect curr to next node
            nxt.next = prev.next  # Move nxt before curr
            prev.next = nxt       # Connect prev to the moved node

        return dummy.next  # Return new head (head may have changed)