
class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
        self.prev = None

class Solution:
    def displayList(self, head):
        # code here
        curr = head
        prev = None
        res = []
        while curr != None:
            res.append(curr.data) # forward traversal
            curr = curr.next
        res1 = res[::-1] # reversal of the forward traversal list
        return [res, res1]

        # # BACKWARD TRAVERSAL
        # curr = head
        # res1 = []
        # while curr is not None:
        #     next_node = curr.next
        #     curr.next = prev
        #     prev = curr
        #     curr = next_node
        #     res1.append(prev.data)
        # return [res, res1]


head = Node(1)
head.next = Node(2)
head.next.prev = head
head.next.next = Node(3)
head.next.next.prev = head.next
head.next.next.next = Node(4)
head.next.next.next.prev = head.next.next
head.next.next.next.next = Node(5)
head.next.next.next.next.prev = head.next.next.next
print(Solution().displayList(head)) #output: [[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]]