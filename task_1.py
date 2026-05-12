class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def find_min(root):
    current = root
    while current.left:
        current = current.left
    return current.value


# Тест
root = Node(10)
root.left = Node(5)
root.right = Node(20)
root.left.left = Node(2)
root.left.right = Node(7)

print("Мінімальне значення:", find_min(root))