# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #find middle of list
        fast = head
        slow = head 
        while fast and fast.next: 
            fast = fast.next.next
            slow = slow.next
        
        #slow = middle now, we want a new prev node as well for reverse
        second = slow.next
        prev = slow.next = None  
        while second:
            temp = second.next 
            second.next = prev
            prev = second 
            second = temp  

        #merge first half and middle half 
        second = prev 
        first = head 
        while second:
            temp1 = first.next
            temp2 = second.next 
            first.next = second 
            second.next = temp1 
            first = temp1
            second = temp2
        