from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        res = 0
        p = 0
        
        while l1 or l2:
            l = l1.val if isinstance(l1, ListNode) else 0
            r = l2.val if isinstance(l2, ListNode) else 0

            res += (l + r) * pow(10, p)
            p += 1

            l1 = l1.next if isinstance(l1, ListNode) else None
            l2 = l2.next if isinstance(l2, ListNode) else None
        
        return self.getListNode(res)

    def getListNode(self, n: int) -> ListNode:
        if n >= 10:
            return ListNode(n % 10, self.getListNode(n // 10))
        else:
            return ListNode(n % 10, None)


Sol = Solution()
l1 = ListNode(2, ListNode(4, ListNode(3)))
l2 = ListNode(5, ListNode(6, ListNode(4)))
ans = Sol.addTwoNumbers(l1, l2)
while ans:
    print(ans.val)
    ans = ans.next