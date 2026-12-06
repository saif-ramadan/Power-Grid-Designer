class HashTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(self.capacity)]

    def _hash(self, key):
        total = 0
        for char in key:
            total = total * 31 + ord(char)
        return total % self.capacity

    def _resize(self, new_capacity):
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.size = 0
        self.buckets = [[] for _ in range(self.capacity)]

        for bucket in old_buckets:
            for key, value in bucket:
                self.insert(key, value)

    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.buckets[index]

        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return

        bucket.append([key, value])
        self.size += 1

        if self.size / self.capacity > 0.75:
            self._resize(self.capacity * 2)

    def get(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for k, v in bucket:
            if k == key:
                return v
        return None

    def contains(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for k, _ in bucket:
            if k == key:
                return True
        return False

    def delete(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.size -= 1
                return
        return False


if __name__ == "__main__":
    HT = HashTable()

    HT.insert("Hesham", 21)
    HT.insert("Saif", 9)
    HT.insert("Nada", 19)
    HT.insert("Omar", 88)
    HT.insert("Nour", 204)
    HT.insert("Youssef", 67)
    HT.insert("Mohamed", 130)
    HT.insert("Tarek", 53)
    HT.insert("Layla", 178)
    HT.insert("Karim", 25)

    # print(HT.get("Mohamed"))
    # print(HT.get("Tarek"))
    # print(HT.get("Ziad"))

    # HT.insert("Mohamed", 87)
    # print(HT.get("Mohamed"))

    # HT.delete("Mohamed")
    # HT.delete("Tarek")
    # HT.delete("Ziad")

    # print(HT.contains("Mohamed"))
    # print(HT.contains("Tarek"))
    # print(HT.contains("Ziad"))
