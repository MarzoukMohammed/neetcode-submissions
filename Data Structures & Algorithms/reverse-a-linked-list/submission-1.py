# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]|int:
        
        def actualReverse(node, log = []):
            if node is None: return log
            log.append(node.val)
            all_log = actualReverse(node.next, log)
            node.val = all_log[0]
            return all_log[1:]
        
        actualReverse(head)
        return head
    