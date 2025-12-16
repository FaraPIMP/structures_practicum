import heapq
from dataclasses import dataclass, field
from typing import Any


@dataclass(order=True)
class PriorityItem:
    priority: int
    item: Any = field(compare=False)


class PriorityQueue:
    def __init__(self):
        self.heap = []
        self.entry_count = 0

    def enqueue(self, item, priority):
        entry = PriorityItem(priority, item)
        heapq.heappush(self.heap, entry)
        self.entry_count += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Очередь с приоритетом пуста")
        entry = heapq.heappop(self.heap)
        return entry.item, entry.priority

    def peek(self):
        if self.is_empty():
            raise IndexError("Очередь с приоритетом пуста")
        return self.heap[0].item, self.heap[0].priority

    def is_empty(self):
        return len(self.heap) == 0

    def size(self):
        return len(self.heap)

    def __len__(self):
        return len(self.heap)


class TaskScheduler:
    def __init__(self):
        self.queue = PriorityQueue()

    def add_task(self, task_name, priority):
        self.queue.enqueue(task_name, priority)
        print(f"Добавлена задача '{task_name}' с приоритетом {priority}")

    def execute_next_task(self):
        if self.queue.is_empty():
            print("Нет задач для выполнения")
            return None
        
        task_name, priority = self.queue.dequeue()
        print(f"Выполняется задача '{task_name}' (приоритет: {priority})")
        return task_name

    def peek_next_task(self):
        if self.queue.is_empty():
            return None
        task_name, priority = self.queue.peek()
        return task_name, priority

    def has_tasks(self):
        return not self.queue.is_empty()


def find_k_smallest(arr, k):
    if k <= 0 or k > len(arr):
        return []
    
    max_heap = []
    
    for num in arr:
        heapq.heappush(max_heap, -num)
        
        if len(max_heap) > k:
            heapq.heappop(max_heap)
    
    result = [-x for x in max_heap]
    result.sort()
    
    return result


def find_k_largest(arr, k):
    if k <= 0 or k > len(arr):
        return []
    
    min_heap = []
    
    for num in arr:
        heapq.heappush(min_heap, num)
        
        if len(min_heap) > k:
            heapq.heappop(min_heap)
    
    result = sorted(min_heap, reverse=True)
    return result


def merge_k_sorted_arrays(arrays):
    min_heap = []
    result = []
    
    for i, arr in enumerate(arrays):
        if arr:
            heapq.heappush(min_heap, (arr[0], i, 0))
    
    while min_heap:
        val, array_idx, element_idx = heapq.heappop(min_heap)
        result.append(val)
        
        if element_idx + 1 < len(arrays[array_idx]):
            next_val = arrays[array_idx][element_idx + 1]
            heapq.heappush(min_heap, (next_val, array_idx, element_idx + 1))
    
    return result


if __name__ == "__main__":
    print("="*60)
    print("ОСНОВНЫЕ ОПЕРАЦИИ ОЧЕРЕДИ С ПРИОРИТЕТОМ")
    print("="*60)
    
    pq = PriorityQueue()
    
    items = [
        ("Process email", 3),
        ("Fix critical bug", 1),
        ("Write documentation", 5),
        ("Code review", 2),
        ("Deploy to production", 1)
    ]
    
    print("\nДобавление элементов:")
    for item, priority in items:
        pq.enqueue(item, priority)
        print(f"  '{item}' (приоритет: {priority})")
    
    print(f"\nРазмер очереди: {pq.size()}")
    
    print("\nПросмотр элемента с наивысшим приоритетом:")
    item, priority = pq.peek()
    print(f"  '{item}' (приоритет: {priority})")
    
    print("\nИзвлечение всех элементов по приоритету:")
    while not pq.is_empty():
        item, priority = pq.dequeue()
        print(f"  '{item}' (приоритет: {priority})")
    
    print("\n" + "="*60)
    print("ПЛАНИРОВЩИК ЗАДАЧ")
    print("="*60)
    
    scheduler = TaskScheduler()
    
    tasks = [
        ("Backup database", 2),
        ("Send notifications", 5),
        ("Process payments", 1),
        ("Generate reports", 3),
        ("Clean cache", 4)
    ]
    
    print("\nДобавление задач:")
    for task, priority in tasks:
        scheduler.add_task(task, priority)
    
    print(f"\nСледующая задача: {scheduler.peek_next_task()}")
    
    print("\nВыполнение всех задач:")
    while scheduler.has_tasks():
        scheduler.execute_next_task()
    
    print("\n" + "="*60)
    print("ПОИСК K НАИМЕНЬШИХ ЭЛЕМЕНТОВ")
    print("="*60)
    
    arr = [7, 10, 4, 3, 20, 15, 8, 2]
    k = 3
    
    print(f"\nМассив: {arr}")
    print(f"K = {k}")
    
    smallest = find_k_smallest(arr, k)
    print(f"K наименьших элементов: {smallest}")
    
    largest = find_k_largest(arr, k)
    print(f"K наибольших элементов: {largest}")
    
    print("\n" + "="*60)
    print("СЛИЯНИЕ K ОТСОРТИРОВАННЫХ МАССИВОВ")
    print("="*60)
    
    sorted_arrays = [
        [1, 4, 7],
        [2, 5, 8],
        [3, 6, 9]
    ]
    
    print("\nОтсортированные массивы:")
    for i, arr in enumerate(sorted_arrays):
        print(f"  Массив {i+1}: {arr}")
    
    merged = merge_k_sorted_arrays(sorted_arrays)
    print(f"\nРезультат слияния: {merged}")
    
    print("\n" + "="*60)
    print("ПРИМЕР ОЧЕРЕДИ С ПРИОРИТЕТОМ")
    print("="*60)
    
    hospital_queue = PriorityQueue()
    
    patients = [
        ("Иван (лёгкая травма)", 5),
        ("Алиса (сильное кровотечение)", 1),
        ("Борис (перелом)", 2),
        ("Карина (осмотр)", 10),
        ("Дмитрий (сердечный приступ)", 1),
        ("Ева (головная боль)", 7)
    ]
    
    print("\nПрибывающие пациенты:")
    for patient, priority in patients:
        hospital_queue.enqueue(patient, priority)
        print(f"  {patient} - Приоритет: {priority}")
    
    print("\nЛечение пациентов по приоритету:")
    while not hospital_queue.is_empty():
        patient, priority = hospital_queue.dequeue()
        print(f"  Лечение: {patient} (Приоритет: {priority})")
