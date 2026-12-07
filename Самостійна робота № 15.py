class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def is_valid_bst(root, low=None, high=None):
    if root is None:
        return True
    if low is not None and root.value <= low:
        return False
    if high is not None and root.value >= high:
        return False
    return is_valid_bst(root.left, low, root.value) and is_valid_bst(root.right, root.value, high)


root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)

print(f"Чи є дерево коректним BST: {is_valid_bst(root)}")