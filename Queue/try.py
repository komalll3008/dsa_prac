class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Queue:
    def __init__(self):
        self.rear=None
        self.front=None

    def enqueue(self,element):
        new_node=Node(element)
        if self.rear is None:
            self.front=self.rear=new_node
            return
        self.rear.next=new_node
        self.rear=new_node

    def dequeue(self):
        if self.rear is None:
            return 'Queue is empty'
        temp=self.front
        self.front=self.front.next
        print('dequed element: ',temp.data)
        return temp.data

    def printq(self):
        temp=self.front
        while temp:
            print(temp.data,end=" ")
            temp=temp.next

q1=Queue()
q1.enqueue(10)
q1.enqueue(20)
q1.enqueue(30)

q1.printq()
q1.dequeue()
q1.printq()