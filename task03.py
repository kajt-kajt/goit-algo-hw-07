from bst import *
from collections import deque


def sum_1(root: Node) -> int|float:
    """
    Sum of all values in BST tree (recursive implementation)
    """
    if root is None:
        return 0
    return sum_1(root.left) + root.val + sum_1(root.right)

def sum_2(root: Node) -> int|float:
    """
    Sum of all values in BST tree (iterative implementation)
    """
    if root is None:
        return 0
    queue = deque()
    queue.append(root)
    result = 0
    while len(queue) > 0:
        curr = queue.popleft()
        result += curr.val
        if curr.left is not None:
            queue.append(curr.left)
        if curr.right is not None:
            queue.append(curr.right)
    return result

