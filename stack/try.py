class Node:
    def __init__(self,val):
        self.data=val
        self.next=None 
class Stack:
    def __init__(self):
        self.top=None

    def isempty(self):
        return self.top is None

    def push(self,element):
        new_node=Node(element)
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.isempty():
            print('Stack is empty')
        else:
            temp=self.top
            self.top=self.top.next
            print('popped:',temp.data)
            temp=None

    def rev(self):
        temp=self.top
        while temp:
            st1.push(temp.data)
            temp=temp.next

    def prints(self):
        temp=self.top
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()

st=Stack()
st1=Stack()
st.push(10)
st.push(100)
st.push(87)

st.prints()
st.rev()
st1.prints()
st.pop()
st.prints()