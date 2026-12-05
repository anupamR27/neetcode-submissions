# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        arr = []
        curr = head

        while curr:
            arr.append(curr)
            curr = curr.next
        
        arr.pop(-n)

        if not arr:
            return None
            
        for i in range(len(arr) - 1):
            arr[i].next = arr[i+1]

        arr[-1].next = None

        return arr[0]