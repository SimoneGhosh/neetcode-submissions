# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        total = 0
        curr = head

        while curr:
            total += 1
            curr = curr.next 

        remove = total - n

        if remove == 0:
            if total == 1:
                return None
            return head.next

        curr = head
        decr = remove
        
        while decr > 1:
            decr -= 1
            print(curr.val)
            curr = curr.next
        
        if curr.next == None:
            curr.next = None
        else:
            curr.next = curr.next.next
        return head