# Q3. Create a queue using a Python list.
# Enqueue 10, 20, 30, 40.
# Dequeue two elements.
# Enqueue 50.
# Display the queue and front element.

queue = []

def enqueue(data):
    queue.append(data)
    print(data, "inserted")

def dequeue():
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print("Deleted:", queue.pop(0))

def display():
    print("Queue:", queue)

def front():
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print("Front element:", queue[0])


enqueue(10)
enqueue(20)
enqueue(30)
enqueue(40)

dequeue()
dequeue()

enqueue(50)

display()
front()