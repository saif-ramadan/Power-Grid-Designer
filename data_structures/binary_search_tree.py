class _Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.right = None
        self.left = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def _insert(self, node, key, value):
        if node is None:
            return _Node(key, value)

        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif key > node.key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value = value

        return node

    def insert(self, key, value):
        self.root = self._insert(self.root, key, value)

    def _search(self, node, key):
        if node is None:
            return None

        if key < node.key:
            return self._search(node.left, key)
        elif key > node.key:
            return self._search(node.right, key)
        else:
            return node.value

    def search(self, key):
        return self._search(self.root, key)

    def _min_node(self, node):
        current = node
        while current.left is not None:
            current = current.left

        return current

    def _delete(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left

            successor = self._min_node(node.right)
            node.key = successor.key
            node.value = successor.value
            node.right = self._delete(node.right, successor.key)

        return node

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _in_order_traversal(self, node):
        if node is None:
            return

        self._in_order_traversal(node.left)
        print(f"{node.key} {node.value}")
        self._in_order_traversal(node.right)

    def in_order_traversal(self):
        self._in_order_traversal(self.root)


if __name__ == "__main__":
    BST = BinarySearchTree()

    BST.insert("Hesham", 21)
    BST.insert("Saif", 9)
    BST.insert("Nada", 19)
    BST.insert("Omar", 88)
    BST.insert("Nour", 204)
    BST.insert("Youssef", 67)
    BST.insert("Mohamed", 130)
    BST.insert("Tarek", 53)
    BST.insert("Layla", 178)
    BST.insert("Karim", 25)

    # print(BST.search("Mohamed"))
    # print(BST.search("Tarek"))
    # print(BST.search("Ziad"))

    # BST.insert("Mohamed", 87)
    # print(BST.search("Mohamed"))

    # BST.delete("Mohamed")
    # BST.delete("Tarek")
    # BST.delete("Ziad")

    # BST.in_order_traversal()
