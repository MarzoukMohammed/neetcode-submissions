# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode], reverse: Optional[ListNode] = None) -> Optional[ListNode]:
        if head is None: return reverse
        # if head.next is None : 
        #     head.next = reverse
        #     return head
        nextt = ListNode(head.val, reverse)
        return self.reverseList(head.next, nextt )
