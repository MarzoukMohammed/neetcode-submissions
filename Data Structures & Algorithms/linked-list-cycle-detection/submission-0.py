# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        table = dict()

        while head is not None:
            if head in table.get(head.val, []): return True
            table[head.val] = table.get(head.val, []) + [head]
            head = head.next
        
        return False