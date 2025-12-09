class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def push_front(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size += 1
        return new_node

    def push_back(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return new_node

    def insert_after(self, node, value):
        if node is None:
            return self.push_front(value)
        
        new_node = Node(value)
        new_node.prev = node
        new_node.next = node.next
        
        if node.next is not None:
            node.next.prev = new_node
        else:
            self.tail = new_node
        
        node.next = new_node
        self.size += 1
        return new_node

    def insert_before(self, node, value):
        if node is None:
            return self.push_back(value)
        
        new_node = Node(value)
        new_node.next = node
        new_node.prev = node.prev
        
        if node.prev is not None:
            node.prev.next = new_node
        else:
            self.head = new_node
        
        node.prev = new_node
        self.size += 1
        return new_node

    def remove_node(self, node):
        if node is None:
            return
        
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next
        
        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        
        self.size -= 1
        return node.value

    def find_node(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def __len__(self):
        return self.size

    def __str__(self):
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.value))
            current = current.next
        return " <-> ".join(values) if values else "Empty"

    def __iter__(self):
        return DoublyLinkedListIterator(self)

    def __reversed__(self):
        return DoublyLinkedListReverseIterator(self)


class DoublyLinkedListIterator:
    def __init__(self, lst):
        self.current = lst.head

    def __iter__(self):
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration
        value = self.current.value
        self.current = self.current.next
        return value


class DoublyLinkedListReverseIterator:
    def __init__(self, lst):
        self.current = lst.tail

    def __iter__(self):
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration
        value = self.current.value
        self.current = self.current.prev
        return value


if __name__ == "__main__":
    lst = DoublyLinkedList()
    
    node1 = lst.push_back(1)
    node2 = lst.push_back(2)
    node3 = lst.push_back(3)
    print(f"Исходный список: {lst}")
    
    node_new = lst.insert_after(node1, 100)
    print(f"После insert_after(node1, 100): {lst}")
    
    lst.insert_before(node3, 200)
    print(f"После insert_before(node3, 200): {lst}")
    
    lst.remove_node(node_new)
    print(f"После remove_node(node_new): {lst}")
    
    print("\nПрямой обход:")
    for value in lst:
        print(value, end=" ")
    print()
    
    print("Обратный обход:")
    for value in reversed(lst):
        print(value, end=" ")
    print()
