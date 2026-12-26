# Priority Queue using List

pq = []

# Insert patient
def enqueue(name, priority):
    pq.append((priority, name))
    pq.sort()

# Delete patient with highest priority
def dequeue():
    if len(pq) == 0:
        print("Queue is empty")
    else:
        patient = pq.pop(0)
        print("Treated Patient:", patient[1])

# Display patients
def display():
    if len(pq) == 0:
        print("Queue is empty")
    else:
        for p in pq:
            print(p[1], "Priority:", p[0])


# Main
enqueue("Rahul", 3)
enqueue("Priya", 1)
enqueue("Amit", 2)
enqueue("Sneha", 1)

display()

dequeue()

display()