# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head
        tmp2 = None
        tail = head
        while curr:
            tmp = curr.next
            if tmp:
                tmp2 = curr.next.next
                curr.next.next = curr
                curr.next = prev
            else:
                tmp2 = None
                curr.next = prev
                tail = curr
                break
            
            if not tmp2:
                tail = tmp
            curr = tmp2
            prev = tmp
                

        return tail