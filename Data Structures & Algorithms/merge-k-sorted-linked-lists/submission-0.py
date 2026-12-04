# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        

        if not lists:
            return None

        # Merge two sorted linked lists
        def mergeTwoLists(l1, l2):
            dummy = ListNode(0)
            current = dummy

            while l1 and l2:
                if l1.val <= l2.val:
                    current.next = l1
                    l1 = l1.next
                else:
                    current.next = l2
                    l2 = l2.next

                current = current.next

            if l1:
                current.next = l1
            else:
                current.next = l2

            return dummy.next

        # Divide and Conquer
        interval = 1

        while interval < len(lists):

            for i in range(0, len(lists) - interval, interval * 2):

                lists[i] = mergeTwoLists(
                    lists[i],
                    lists[i + interval]
                )

            interval *= 2

        return lists[0]