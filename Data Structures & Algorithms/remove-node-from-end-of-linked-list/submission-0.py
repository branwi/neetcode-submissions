# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp = head
        prev = temp
        length = 0
        while temp:
            length += 1
            temp = temp.next
        if length == n:
            return head.next
        length -= n
        temp = head
        while length > 0:
            prev = temp
            temp = temp.next
            length -= 1
        
        prev.next = temp.next if temp is not None else None
        return head