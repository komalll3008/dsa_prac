# Priority Queue using List

# pq = []

# # Insert patient
# def enqueue(name, priority):
#     pq.append((priority, name))
#     pq.sort()

# # Delete patient with highest priority
# def dequeue():
#     if len(pq) == 0:
#         print("Queue is empty")
#     else:
#         patient = pq.pop(0)
#         print("Treated Patient:", patient[1])

# # Display patients
# def display():
#     if len(pq) == 0:
#         print("Queue is empty")
#     else:
#         for p in pq:
#             print(p[1], "Priority:", p[0])


# # Main
# enqueue("Rahul", 3)
# enqueue("Priya", 1)
# enqueue("Amit", 2)
# enqueue("Sneha", 1)

# display()

# dequeue()

# display()






pq = []

def add_patient():
    name = input("Enter patient name: ")
    condition = input("Enter condition: ")

    if condition == "Critical":
        priority = 1
    elif condition == "Serious":
        priority = 2
    else:
        priority = 3

    pq.append((priority, name))
    pq.sort()
    print("Patient added")

def treat_patient():
    if len(pq) == 0:
        print("No patients")
    else:
        p = pq.pop(0)
        print("Treating:", p[1])

def display():
    for p in pq:
        print(p[1], p[0])

while True:
    print("\n1.Add Patient")
    print("2.Treat Patient")
    print("3.Display")
    print("4.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        add_patient()
    elif ch == 2:
        treat_patient()
    elif ch == 3:
        display()
    elif ch == 4:
        break