# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        result = ListNode()
        current = result
        while(list1 is not None and list2 is not None):
            current.next = ListNode()
            current = current.next

            if list1.val < list2.val:
                current.val = list1.val
                list1 = list1.next
            else:
                current.val = list2.val
                list2 = list2.next
        if list1 is None:
            current.next = list2
            
        if list2 is None:
            current.next = list1
            print("out in : ", current.val)
            
        return result.next