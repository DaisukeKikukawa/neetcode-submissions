# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        while list1 and list2:          # 両方にまだ箱がある間
            if list1.val <= list2.val:
                tail.next = list1       # 小さいほうを末尾につなぐ
                list1 = list1.next      # その山札を1つ進める
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next            # 末尾の名札を進める

        if list1:                  
            tail.next = list1      
        else:                      
            tail.next = list2

        return dummy.next