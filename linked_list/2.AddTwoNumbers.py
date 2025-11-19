# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # what we can do is: we iterate node by node in each of the linked lists
        # then, we sum the values of these nodes (sum += node1 + node2)
        # if the sum < 10, node.val = sum, else, node.val = sum % 10 and sum //= 10
        # we iterate node by node while there is a node in one of the linked lists

        # 1, 2, 7 (smaller)
        # 1, 4, 5, 7, 8 (bigger)
        # 2, 6, 2, 8, 8

        # while smaller:
        # concat (rest of) bigger

        r = ListNode()
        cur = r
        sum = 0

        while l1 and l2:
            sum += l1.val + l2.val
            cur.next = ListNode(val=sum % 10)
            sum //=10

            cur = cur.next

            l1 = l1.next
            l2 = l2.next

        while l1:
            sum += l1.val
            cur.next = ListNode(sum % 10)
            sum //= 10
            cur = cur.next

            l1 = l1.next

        while l2: 
            sum += l2.val
            r.next = ListNode(sum % 10)
            sum //= 10
            cur = cur.next

            l2 = l2.next

        while sum > 0:
            cur.next = ListNode(sum % 10)
            sum //= 10
            cur = cur.next

        # we have to ignore the first node.val (0)

        return r.next