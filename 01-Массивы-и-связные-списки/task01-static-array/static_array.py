class StaticArray:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
        self.size = 0

    def push_back(self, value):
        if self.size >= self.capacity:
            raise OverflowError("Массив полон")
        self.data[self.size] = value
        self.size += 1

    def push_front(self, value):
        if self.size >= self.capacity:
            raise OverflowError("Массив полон")
        for i in range(self.size, 0, -1):
            self.data[i] = self.data[i - 1]
        self.data[0] = value
        self.size += 1

    def insert(self, index, value):
        if self.size >= self.capacity:
            raise OverflowError("Массив полон")
        if index < 0 or index > self.size:
            raise IndexError("Индекс вне диапазона")
        for i in range(self.size, index, -1):
            self.data[i] = self.data[i - 1]
        self.data[index] = value
        self.size += 1

    def remove(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Индекс вне диапазона")
        value = self.data[index]
        for i in range(index, self.size - 1):
            self.data[i] = self.data[i + 1]
        self.data[self.size - 1] = None
        self.size -= 1
        return value

    def find(self, value):
        for i in range(self.size):
            if self.data[i] == value:
                return i
        return -1

    def get(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Индекс вне диапазона")
        return self.data[index]

    def __len__(self):
        return self.size

    def __str__(self):
        return str(self.data[:self.size])


if __name__ == "__main__":
    arr = StaticArray(10)
    
    arr.push_back(1)
    arr.push_back(2)
    arr.push_back(3)
    print(f"После push_back(1,2,3): {arr}")
    
    arr.push_front(0)
    print(f"После push_front(0): {arr}")
    
    arr.insert(2, 100)
    print(f"После insert(2, 100): {arr}")
    
    removed = arr.remove(2)
    print(f"Удалённый элемент по индексу 2: {removed}")
    print(f"После remove(2): {arr}")
    
    idx = arr.find(2)
    print(f"Индекс значения 2: {idx}")
    
    idx = arr.find(999)
    print(f"Индекс значения 999: {idx}")
