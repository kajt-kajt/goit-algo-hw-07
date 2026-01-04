from bst import *

def find_min_value_1(root: Node) -> Node:
    """
    Recursive implementation of searching the smallest value in BST.
    According to convention smallest value would be left most node/leaf
    """
    if root is None:
        return None
    if root.left is None:
        return root
    return find_min_value_1(root.left)

def find_min_value_2(root: Node) -> Node:
    """
    Iterative implementation of searching the smallest value in BST.
    According to convention smallest value would be left most node/leaf
    """
    if root is None:
        return None
    curr = root
    while curr.left is not None:
        curr = curr.left
    return curr

