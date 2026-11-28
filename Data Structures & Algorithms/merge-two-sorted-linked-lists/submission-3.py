# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Clarify / assumptions / edge cases
        if not (list1 or list2):
            return None
        if not list1:
            return list2
        if not list2:
            return list1
        
        # both exist
        dummy = ListNode(val = 0, next = None)
        l1, l2 = list1, list2

        # append pointer
        curr = dummy

        while l1 and l2:
            if l1.val < l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next
        
        # when this breaks, either can be non-empty
        if l1:
            curr.next = l1
        elif l2: 
            curr.next = l2
        
        return dummy.next

        

        