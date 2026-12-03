class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Stack:
    def __init__(self):
        self.top=None
        self._size=0
    def isEmpty (self):
        return self.top is None
    def size (self):
        return self._size
    def push (self, item):
        newNode= Node(item)
        newNode.next= self.top
        self.top= newNode
        self._size+=1
    def pop (self):
        if self.isEmpty():
            print("Cannot pop from Empty stack")
            return None
        else:
            value= self.top.data
            self.top= self.top.next
            self._size-=1
            return value
    def peek (self):
        if self.isEmpty():
            print("Peek from Empty stack")
            return None
        else:
            return self.top.data

class Queue:
        def __init__ (self):
            self.top= None
            self.tail= None
            self._size=0
        def isEmpty (self):
            return self.top is None
        def size (self):
            return self._size
        
        def enqueue (self, item):
            newNode= Node(item)
            if self.isEmpty():
                self.top= newNode
                self.tail= newNode
            else:
                self.tail.next= newNode
                self.tail= newNode
            self._size+=1
        def dequeue(self):
            if self.isEmpty():
                print("Cannot dequeue from Empty queue")
                return None
            value = self.top.data
            self.top = self.top.next
            if self.top is None:   
                self.tail = None
            self._size -= 1
            return value
        def peek (self):
            if self.isEmpty():
                print("Peek from Empty queue")
                return None
            else:
                return self.top.data

if __name__ == "__main__":
    print("Testing Stack:")
    s = Stack()
    s.push("Saif")
    s.push("Hesham")
    s.push("Nada")
    print("Top:", s.peek())
    print("Popped:", s.pop())
    print("Size:", s.size())

    print("\nTesting Queue:")
    q = Queue()
    q.enqueue("Saif")
    q.enqueue("Hesham")
    q.enqueue("Nada")
    print("Front:", q.peek())
    print("Dequeued:", q.dequeue())
    print("Size:", q.size())