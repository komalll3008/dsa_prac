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

    def height(self, root):
        if root is None:
            return -1

        left_height = self.height(root.left)
        right_height = self.height(root.right)

        return 1 + max(left_height, right_height)


b = BST()

values = [40, 20, 60, 10, 30, 50, 70, 5]

for i in values:
    b.root = b.insert(b.root, i)

print("Height of BST:", b.height(b.root))