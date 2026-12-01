# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        l = 0
        t = head

        while t is not None:
            t = t.next
            l += 1
        
        prev = None
        cur = head
        for _ in range(l-n):
            prev = cur
            cur = cur.next

        if cur == head:
            return head.next

        prev.next = cur.next

        return head