class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)

        return root

    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)


b = BST()

values = [45, 25, 65, 15, 35, 55, 75]

for i in values:
    b.root = b.insert(b.root, i)

if b.search(b.root, 55):
    print("55 Found")
else:
    print("55 Not Found")

if b.search(b.root, 100):
    print("100 Found")
else:
    print("100 Not Found")