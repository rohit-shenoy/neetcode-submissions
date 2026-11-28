# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 3 steps: break list into half using s-f; start f at head + 1; breaks at slow.next = second
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None

        # Reverse the second ll starting at second
        curr, prev = second, None
        while curr:
            temp = curr.next
            curr.next = prev
            curr, prev = temp, curr
        
        first = head
        second = prev
        # re-order one by one
        while second: # second is shorter or equal
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2