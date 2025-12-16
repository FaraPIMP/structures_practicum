class MinHeap:
    def __init__(self):
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left_child(self, i):
        return 2 * i + 1

    def right_child(self, i):
        return 2 * i + 2

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def insert(self, value):
        self.heap.append(value)
        self._heapify_up(len(self.heap) - 1)

    def _heapify_up(self, i):
        while i > 0 and self.heap[i] < self.heap[self.parent(i)]:
            self.swap(i, self.parent(i))
            i = self.parent(i)

    def extract_min(self):
        if len(self.heap) == 0:
            raise IndexError("Куча пуста")
        
        if len(self.heap) == 1:
            return self.heap.pop()
        
        min_value = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)
        
        return min_value

    def _heapify_down(self, i):
        while True:
            smallest = i
            left = self.left_child(i)
            right = self.right_child(i)
            
            if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
                smallest = left
            
            if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
                smallest = right
            
            if smallest == i:
                break
            
            self.swap(i, smallest)
            i = smallest

    def get_min(self):
        if len(self.heap) == 0:
            raise IndexError("Куча пуста")
        return self.heap[0]

    def size(self):
        return len(self.heap)

    def is_empty(self):
        return len(self.heap) == 0

    def build_heap(self, arr):
        self.heap = arr[:]
        for i in range(len(self.heap) // 2 - 1, -1, -1):
            self._heapify_down(i)

    def heap_sort(self, arr):
        self.build_heap(arr)
        sorted_arr = []
        
        while not self.is_empty():
            sorted_arr.append(self.extract_min())
        
        return sorted_arr

    def visualize(self):
        if not self.heap:
            print("Куча пуста")
            return
        
        print("\nМассив кучи:", self.heap)
        print("\nСтруктура дерева:")
        self._print_tree(0, "", True)

    def _print_tree(self, index, prefix, is_tail):
        if index >= len(self.heap):
            return
        
        print(prefix + ("└── " if is_tail else "├── ") + str(self.heap[index]))
        
        left = self.left_child(index)
        right = self.right_child(index)
        
        if left < len(self.heap) or right < len(self.heap):
            if right < len(self.heap):
                self._print_tree(left, prefix + ("    " if is_tail else "│   "), False)
                self._print_tree(right, prefix + ("    " if is_tail else "│   "), True)
            else:
                self._print_tree(left, prefix + ("    " if is_tail else "│   "), True)


if __name__ == "__main__":
    print("="*60)
    print("ОПЕРАЦИИ С МИН-КУЧЕЙ")
    print("="*60)
    
    heap = MinHeap()
    
    values = [15, 10, 20, 8, 25, 30, 12]
    print("\nВставка значений:", values)
    for val in values:
        heap.insert(val)
        print(f"  Вставлено {val}")
    
    heap.visualize()
    
    print(f"\nМинимальный элемент: {heap.get_min()}")
    print(f"Размер кучи: {heap.size()}")
    
    print("\nИзвлечение минимальных элементов:")
    for _ in range(3):
        min_val = heap.extract_min()
        print(f"  Извлечено: {min_val}")
    
    heap.visualize()
    
    print("\n" + "="*60)
    print("ПОСТРОЕНИЕ КУЧИ ИЗ МАССИВА")
    print("="*60)
    
    arr = [50, 30, 20, 15, 10, 8, 16]
    print(f"\nИсходный массив: {arr}")
    
    heap2 = MinHeap()
    heap2.build_heap(arr)
    print(f"После heapify: {heap2.heap}")
    
    heap2.visualize()
    
    print("\n" + "="*60)
    print("ПИРАМИДАЛЬНАЯ СОРТИРОВКА")
    print("="*60)
    
    unsorted = [64, 34, 25, 12, 22, 11, 90]
    print(f"\nНеотсортированный массив: {unsorted}")
    
    heap3 = MinHeap()
    sorted_arr = heap3.heap_sort(unsorted)
    print(f"Отсортированный массив: {sorted_arr}")
    
    print("\n" + "="*60)
    print("ПОШАГОВОЕ ИЗВЛЕЧЕНИЕ")
    print("="*60)
    
    heap4 = MinHeap()
    heap4.build_heap([5, 3, 7, 1, 9, 4, 6])
    
    print("\nНачальная куча:")
    heap4.visualize()
    
    print("\nИзвлечение всех элементов по порядку:")
    while not heap4.is_empty():
        min_val = heap4.extract_min()
        print(f"\nИзвлечено: {min_val}")
        if not heap4.is_empty():
            print(f"Оставшаяся куча: {heap4.heap}")
