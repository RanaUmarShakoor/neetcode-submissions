# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        cur = head

        while cur and cur.next and cur.next.next:
            p = None
            t = cur

            # Find the last node
            while t.next:
                p = t
                t = t.next

            # Detach the last node
            p.next = None

            # Insert it after current node
            t.next = cur.next
            cur.next = t

            # Move to the next node
            cur = t.next