class Node:
    def __init__(self, val: int,  key: int):
        self.val = val
        self.key = key
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.cache = {}
        self.tail = Node(None, None)
        self.head = Node(None, None)
        self.tail.next = self.head
        self.head.prev = self.tail
        

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            a = node.prev
            b = node.next
            a.next = b
            b.prev = a

            a = self.head.prev
            b = self.head
            a.next = node
            node.prev = a
            node.next = b
            b.prev = node

            return self.cache[key].val
        else:
            return -1

        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            node = self.cache[key]
            a = node.prev
            b = node.next
            a.next = b
            b.prev = a

            a = self.head.prev
            b = self.head
            a.next = node
            node.prev = a
            node.next = b
            b.prev = node


        else:
            if self.size + 1 > self.capacity:
                a = self.tail
                node = self.tail.next
                b = node.next

                a.next = b
                b.prev = a

                del self.cache[node.key]
                selfsize = self.size - 1


            newNode = Node(value, key)
            a = self.head.prev
            b = self.head
            a.next = newNode
            newNode.prev = a
            newNode.next = b
            b.prev = newNode
            self.cache[key] = newNode
            self.size = self.size + 1

        
