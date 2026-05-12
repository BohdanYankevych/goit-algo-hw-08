class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def sum_tree(root):
    if root is None:
        return 0
    return root.value + sum_tree(root.left) + sum_tree(root.right)


# Тест
root = Node(10)
root.left = Node(5)
root.right = Node(20)
root.left.left = Node(2)
root.left.right = Node(7)

print("Сума всіх значень:", sum_tree(root))