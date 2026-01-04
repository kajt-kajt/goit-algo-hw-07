from bst import *

def find_max_value_1(root: Node) -> Node:
    """
    Recursive implementation of searching the biggest value in BST.
    According to convention biggest value would be right most node/leaf
    """
    if root is None:
        return None
    if root.right is None:
        return root
    return find_max_value_1(root.right)

def find_max_value_2(root: Node) -> Node:
    """
    Iterative implementation of searching the biggest value in BST.
    According to convention biggest value would be right most node/leaf
    """
    if root is None:
        return None
    curr = root
    while curr.right is not None:
        curr = curr.right
    return curr
