
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert_node(self, root, key):
        if root is None:
            return Node(key)

        if key < root.key:
            root.left = self.insert_node(root.left, key)
        elif key > root.key:
            root.right = self.insert_node(root.right, key)

        return root

    def insert(self, key):
        self.root = self.insert_node(self.root, key)

    def search_node(self, root, key):
        if root is None:
            return False

        if root.key == key:
            return True

        if key < root.key:
            return self.search_node(root.left, key)

        return self.search_node(root.right, key)

    def search(self, key):
        return self.search_node(self.root, key)

    def min_value_node(self, node):
        current = node

        while current.left:
            current = current.left

        return current

    def delete_node(self, root, key):
        if root is None:
            return None

        if key < root.key:
            root.left = self.delete_node(root.left, key)

        elif key > root.key:
            root.right = self.delete_node(root.right, key)

        else:
            if root.left is None:
                return root.right

            if root.right is None:
                return root.left

            successor = self.min_value_node(root.right)
            root.key = successor.key
            root.right = self.delete_node(root.right, successor.key)

        return root

    def delete(self, key):
        self.root = self.delete_node(self.root, key)

    def inorder(self):
        result = []

        def traverse(node):
            if node:
                traverse(node.left)
                result.append(node.key)
                traverse(node.right)

        traverse(self.root)
        return result

if __name__ == "__main__":
    bst = BST()

    for key in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
        bst.insert(key)

    print(bst.inorder())
    print(bst.search(35))
    print(bst.search(99))

    bst.delete(20)
    bst.delete(40)

    print(bst.inorder())
