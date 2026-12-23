# Q1. Create a singly linked list containing
# 10, 20, 30, 40, 50 and reverse the linked list
# without using built-in list reversal.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def reverse(self):
        prev = None
        curr = self.head

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        self.head = prev

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


ll = LinkedList()

for i in [10, 20, 30, 40, 50]:
    ll.append(i)

print("Original List:")
ll.display()

ll.reverse()

print("Reversed List:")
ll.display()