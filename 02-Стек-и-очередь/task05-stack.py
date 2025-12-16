class StackArray:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Стек пуст")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Стек пуст")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def __str__(self):
        return str(self.items)


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class StackLinkedList:
    def __init__(self):
        self.top = None
        self.size_count = 0

    def push(self, item):
        new_node = Node(item)
        new_node.next = self.top
        self.top = new_node
        self.size_count += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Стек пуст")
        value = self.top.value
        self.top = self.top.next
        self.size_count -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("Стек пуст")
        return self.top.value

    def is_empty(self):
        return self.top is None

    def size(self):
        return self.size_count

    def __str__(self):
        values = []
        current = self.top
        while current:
            values.append(str(current.value))
            current = current.next
        return "[" + ", ".join(values) + "]"


def check_brackets(s):
    stack = StackArray()
    pairs = {'(': ')', '[': ']', '{': '}'}
    
    for char in s:
        if char in pairs:
            stack.push(char)
        elif char in pairs.values():
            if stack.is_empty():
                return False
            if pairs[stack.pop()] != char:
                return False
    
    return stack.is_empty()


if __name__ == "__main__":
    print("=== Стек на массиве ===")
    stack1 = StackArray()
    stack1.push(1)
    stack1.push(2)
    stack1.push(3)
    print(f"Стек: {stack1}")
    print(f"Pop: {stack1.pop()}")
    print(f"Peek: {stack1.peek()}")
    print(f"Стек: {stack1}")
    
    print("\n=== Стек на связном списке ===")
    stack2 = StackLinkedList()
    stack2.push(1)
    stack2.push(2)
    stack2.push(3)
    print(f"Стек: {stack2}")
    print(f"Pop: {stack2.pop()}")
    print(f"Peek: {stack2.peek()}")
    print(f"Стек: {stack2}")
    
    print("\n=== Проверка скобок ===")
    test_cases = [
        "()",
        "()[]{}",
        "(]",
        "([)]",
        "{[]}",
        "((()))",
        "(()",
        ""
    ]
    
    for test in test_cases:
        result = check_brackets(test)
        print(f"'{test}' -> {result}")
