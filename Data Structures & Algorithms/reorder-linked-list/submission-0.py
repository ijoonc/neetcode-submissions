# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        size = 0 
        temp = head
        while temp:
            size += 1
            temp = temp.next
        
        half = size // 2
        midway = head
        while half:
            midway = midway.next
            half -= 1
        
        # reverse
        prev = None
        temp = midway
        while temp:
            next = temp.next
            temp.next = prev
            prev = temp
            temp = next
                
        p = head
        midway = prev
        while p.next and midway.next:
            next = p.next
            nextM = midway.next

            p.next = midway
            p = next
            midway.next = p
            midway = nextM
        
        return
