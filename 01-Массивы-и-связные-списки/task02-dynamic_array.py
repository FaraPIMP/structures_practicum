import time


class DynamicArray:
    def __init__(self, initial_capacity=4):
        self.capacity = initial_capacity
        self.data = [None] * initial_capacity
        self.size = 0

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self.size):
            new_data[i] = self.data[i]
        self.data = new_data
        self.capacity = new_capacity

    def push_back(self, value):
        if self.size >= self.capacity:
            self._resize(self.capacity * 2)
        self.data[self.size] = value
        self.size += 1

    def push_front(self, value):
        if self.size >= self.capacity:
            self._resize(self.capacity * 2)
        for i in range(self.size, 0, -1):
            self.data[i] = self.data[i - 1]
        self.data[0] = value
        self.size += 1

    def insert(self, index, value):
        if index < 0 or index > self.size:
            raise IndexError("Индекс вне диапазона")
        if self.size >= self.capacity:
            self._resize(self.capacity * 2)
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


def benchmark_comparison():
    n = 100000

    dynamic_arr = DynamicArray()
    start = time.time()
    for i in range(n):
        dynamic_arr.push_back(i)
    dynamic_time = time.time() - start
    print(f"Динамический массив: {n} вставок за {dynamic_time:.4f} секунд")

    python_list = []
    start = time.time()
    for i in range(n):
        python_list.append(i)
    list_time = time.time() - start
    print(f"Python list: {n} вставок за {list_time:.4f} секунд")


if __name__ == "__main__":
    arr = DynamicArray()
    
    for i in range(10):
        arr.push_back(i)
        print(f"Размер: {arr.size}, Ёмкость: {arr.capacity}")
    
    print(f"\nМассив: {arr}")
    
    print("\n--- Бенчмарк ---")
    benchmark_comparison()
