
from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def inorder(node, result):
    if node:
        inorder(node.left, result)
        result.append(node.data)
        inorder(node.right, result)

def preorder(node, result):
    if node:
        result.append(node.data)
        preorder(node.left, result)
        preorder(node.right, result)

def postorder(node, result):
    if node:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(node.data)

def level_order(root):
    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        result.append(node.data)

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    return result

root = Node(15)
root.left = Node(10)
root.right = Node(25)
root.left.left = Node(4)
root.left.right = Node(12)
root.right.left = Node(20)
root.right.right = Node(30)
root.left.left.left = Node(2)
root.left.left.right = Node(6)

inorder_result = []
preorder_result = []
postorder_result = []

inorder(root, inorder_result)
preorder(root, preorder_result)
postorder(root, postorder_result)

print("Inorder:", *inorder_result)
print("Preorder:", *preorder_result)
print("Postorder:", *postorder_result)
print("Level-order:", *level_order(root))
