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

    def minimum(self, root):
        while root.left:
            root = root.left
        return root.data

    def maximum(self, root):
        while root.right:
            root = root.right
        return root.data


b = BST()

values = [50, 30, 70, 20, 40, 60, 90, 10, 80]

for i in values:
    b.root = b.insert(b.root, i)

print("Minimum:", b.minimum(b.root))
print("Maximum:", b.maximum(b.root))