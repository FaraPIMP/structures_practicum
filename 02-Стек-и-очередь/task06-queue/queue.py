class QueueCircularArray:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.data = [None] * capacity
        self.front = 0
        self.rear = 0
        self.size = 0

    def enqueue(self, item):
        if self.size >= self.capacity:
            raise OverflowError("Очередь полна")
        self.data[self.rear] = item
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Очередь пуста")
        item = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("Очередь пуста")
        return self.data[self.front]

    def is_empty(self):
        return self.size == 0

    def __len__(self):
        return self.size

    def __str__(self):
        if self.is_empty():
            return "[]"
        items = []
        index = self.front
        for _ in range(self.size):
            items.append(str(self.data[index]))
            index = (index + 1) % self.capacity
        return "[" + ", ".join(items) + "]"


class QueueTwoStacks:
    def __init__(self):
        self.stack_in = []
        self.stack_out = []

    def enqueue(self, item):
        self.stack_in.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Очередь пуста")
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Очередь пуста")
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out[-1]

    def is_empty(self):
        return len(self.stack_in) == 0 and len(self.stack_out) == 0

    def __len__(self):
        return len(self.stack_in) + len(self.stack_out)

    def __str__(self):
        items = list(reversed(self.stack_out)) + self.stack_in
        return str(items)


if __name__ == "__main__":
    print("=== Очередь на кольцевом массиве ===")
    queue1 = QueueCircularArray(5)
    
    for i in range(1, 4):
        queue1.enqueue(i)
    print(f"После enqueue(1,2,3): {queue1}")
    
    print(f"Dequeue: {queue1.dequeue()}")
    print(f"После dequeue: {queue1}")
    
    queue1.enqueue(4)
    queue1.enqueue(5)
    print(f"После enqueue(4,5): {queue1}")
    
    print(f"Peek: {queue1.peek()}")
    
    print("\n=== Очередь на двух стеках ===")
    queue2 = QueueTwoStacks()
    
    for i in range(1, 4):
        queue2.enqueue(i)
    print(f"После enqueue(1,2,3): {queue2}")
    
    print(f"Dequeue: {queue2.dequeue()}")
    print(f"После dequeue: {queue2}")
    
    queue2.enqueue(4)
    queue2.enqueue(5)
    print(f"После enqueue(4,5): {queue2}")
    
    print(f"Peek: {queue2.peek()}")
    
    print(f"Dequeue: {queue2.dequeue()}")
    print(f"После dequeue: {queue2}")
