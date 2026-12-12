# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        curr = head

        while curr:
            group = []
            for i in range(k):
                if not curr:
                    break
                value = curr.val
                group.append(value)
                curr = curr.next

            if len(group) == k:
                group.reverse()
            
            
            for val in group:
                tail.next = ListNode(val)
                tail = tail.next
        
        return dummy.next
