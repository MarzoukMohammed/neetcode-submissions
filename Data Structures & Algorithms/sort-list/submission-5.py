# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None : return None

        result = []
        while head is not None:
            result.append(head.val)
            head = head.next        
        result.sort()
        return self.to_linkedList(result)

    def to_linkedList(self, vals):
        head = ListNode(vals[0])
        node = head
        for i in vals[1:]:
            node.next = ListNode(i)
            node = node.next
        return head