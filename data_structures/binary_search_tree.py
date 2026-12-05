class BinarySearchTree:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.right = None
        self.left = None

    def insert(self, key, value):
        if key < self.key:
            if self.left is None:
                self.left = BinarySearchTree(key, value)
            else:
                self.left.insert(key, value)
        elif key > self.key:
            if self.right is None:
                self.right = BinarySearchTree(key, value)
            else:
                self.right.insert(key, value)
        else:
            self.value = value

    def search(self, key):
        if key < self.key:
            if self.left is None:
                return None
            return self.left.search(key)
        elif key > self.key:
            if self.right is None:
                return None
            return self.right.search(key)
        else:
            return self.value

    def _min_node(self):
        current = self
        while current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        if key < self.key:
            if self.left is not None:
                self.left = self.left.delete(key)
        elif key > self.key:
            if self.right is not None:
                self.right = self.right.delete(key)
        else:
            if self.left is None:
                return self.right
            elif self.right is None:
                return self.left

            successor = self.right._min_node()
            self.key = successor.key
            self.value = successor.value
            self.right = self.right.delete(successor.key)

        return self

    def in_order_traversal(self):
        if self.left is not None:
            self.left.in_order_traversal()
        print(f"{self.key} {self.value}")
        if self.right is not None:
            self.right.in_order_traversal()


if __name__ == "__main__":
    BST = BinarySearchTree("Mohamed", 99)

    BST.insert("Ahmed", 155)
    BST.insert("Ziad", 11)
    BST.insert("Salma", 42)
    BST.insert("Omar", 88)
    BST.insert("Nour", 204)
    BST.insert("Youssef", 67)
    BST.insert("Hana", 130)
    BST.insert("Tarek", 53)
    BST.insert("Layla", 178)
    BST.insert("Karim", 25)

    # print(BST.search("Mohamed"))
    # print(BST.search("Ahmed"))
    # print(BST.search("Ziad"))

    # BST.delete("Youssef")

    BST.in_order_traversal()
