# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        temp = head
        while temp:
            size += 1
            temp = temp.next
        
        size -= n

        if not size:
            return head.next

        temp = head

        prev = None
        next = head.next
        while size:
            size -= 1
            prev = temp
            temp = next
            next = temp.next
        
        
        prev.next = next
        temp.next = None

        return head


        