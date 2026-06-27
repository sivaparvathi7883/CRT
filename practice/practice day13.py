
# # Day 13: Linked List LeetCode Problems & Solutions


# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# def reverseList(head: ListNode) -> ListNode:
#     prev = None
#     curr = head
#     while curr:
#         next = curr.next
#         curr.next = prev       
#         prev = curr        
#         curr = next     
#     return prev



# def mergeTwoLists(list1: ListNode, list2: ListNode) -> ListNode:
#     dummy = ListNode(-1)
#     current = dummy
#     while list1 and list2:
#         if list1.val <= list2.val:
#             current.next = list1
#             list1 = list1.next
#         else:
#             current.next = list2
#             list2 = list2.next
#         current = current.next
#     current.next = list1 if list1 else list2
#     return dummy.next



# def hasCycle(head: ListNode) -> bool:
#     slow = head
#     fast = head
#     while fast and fast.next:
#         slow = slow.next          
#         fast = fast.next.next     
#         if slow == fast:          
#             return True 
#     return False


# def middleNode(head: ListNode) -> ListNode:
#     slow = head
#     fast = head
#     while fast and fast.next:
#         slow = slow.next
#         fast = fast.next.next
#     return slow



# def removeNthFromEnd(head: ListNode, n: int) -> ListNode:
#     dummy = ListNode(0, head)
#     slow = dummy
#     fast = head
#     for _ in range(n):
#         fast = fast.next
#     while fast:
#         slow = slow.next
#         fast = fast.next
#     slow.next = slow.next.next
#     return dummy.next



# def print_list(head):
#     elements = []
#     while head:
#         elements.append(str(head.val))
#         head = head.next
#     print(" -> ".join(elements) + " -> None")
# if __name__ == "__main__":
#     head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
#     print("Original List:")
#     print_list(head)
#     print("Reversed List:")
#     print_list(reverseList(head))