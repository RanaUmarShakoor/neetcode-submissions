# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = None
        if head and head.next:
            fast = head.next.next

        while slow and fast:
            if slow == fast:
                return True
            slow = slow.next
            fast = fast.next
            if fast and fast.next:
                fast = fast.next
        
        return False