from collections import deque
import random
import time


# 01. Класс Queue (очередь по принципу FIFO — первым пришёл, первым ушёл)
class Queue:
    def __init__(self):
        self.items = deque()

    def is_empty(self) -> bool:
        """Проверяет, пуста ли очередь."""
        return len(self.items) == 0

    def enqueue(self, item) -> None:
        """Добавляет элемент в конец очереди."""
        self.items.append(item)

    def dequeue(self):
        """Удаляет и возвращает первый элемент из начала очереди за O(1)."""
        if self.is_empty():
            raise IndexError("Невозможно выполнить dequeue: очередь пуста")
        return self.items.popleft()

    def peek(self):
        """Возвращает первый элемент очереди без его удаления."""
        if self.is_empty():
            raise IndexError("Невозможно выполнить peek: очередь пуста")
        return self.items[0]


# 02. Моделирование процесса обработки задач в очереди
def process_tasks(tasks: list[tuple[str, int]]) -> None:
    task_queue = Queue()
    for task in tasks:
        task_queue.enqueue(task)

    current_time = 0
    print("=== 02. Моделирование обработки задач в очереди ===")
    while not task_queue.is_empty():
        task_name, duration = task_queue.dequeue()
        current_time += duration
        print(
            f"Задача '{task_name}' (длительность: {duration} мин.) "
            f"завершена на {current_time}-й минуте."
        )
    print(f"Все задачи выполнены. Общее время: {current_time} мин.\n")


# 03. Сортировка слиянием (MergeSort)
def merge_sort(arr: list) -> list:
    # Базовый случай: список из 0 или 1 элемента уже отсортирован
    if len(arr) <= 1:
        return arr

    # Делим список пополам
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    # Сливаем две отсортированные половины
    return _merge(left_half, right_half)


def _merge(left: list, right: list) -> list:
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# Сортировка пузырьком (Bubble Sort) для сравнения в пункте 04
def bubble_sort(arr: list) -> list:
    data = arr.copy()
    n = len(data)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break
    return data


if __name__ == "__main__":
    # Проверка 01
    print("=== 01. Проверка основных операций Queue ===")
    q = Queue()
    print("Очередь пуста?", q.is_empty())
    q.enqueue("Клиент 1")
    q.enqueue("Клиент 2")
    q.enqueue("Клиент 3")
    print("Первый в очереди (peek):", q.peek())
    print("Обслужен (dequeue):     ", q.dequeue())
    print("Теперь первый (peek):   ", q.peek())
    print("Очередь пуста?", q.is_empty(), "\n")

    # Проверка 02
    tasks_list = [
        ("Выгрузка отчёта", 5),
        ("Проверка остатков", 12),
        ("Отправка сводки", 3),
        ("Обновление базы", 10),
    ]
    process_tasks(tasks_list)

    # Проверка 03
    sample_data = [38, 27, 43, 3, 9, 82, 10]
    print("=== 03. Пример сортировки слиянием (MergeSort) ===")
    print("До сортировки:   ", sample_data)
    print("После MergeSort: ", merge_sort(sample_data), "\n")

    # Проверка 04
    print("=== 04. Сравнение времени выполнения (MergeSort vs Bubble Sort) ===")
    sizes = [10, 100, 1000, 3000]
    iterations = 50
    random.seed(42)

    for size in sizes:
        test_data = [random.randint(1, 10000) for _ in range(size)]

        start = time.perf_counter()
        for _ in range(iterations):
            merge_sort(test_data)
        ms_time = (time.perf_counter() - start) / iterations * 1000  # в мс

        start = time.perf_counter()
        for _ in range(iterations):
            bubble_sort(test_data)
        bs_time = (time.perf_counter() - start) / iterations * 1000  # в мс

        print(
            f"Размер {size:4d} | "
            f"MergeSort: {ms_time:7.4f} мс | "
            f"Bubble Sort: {bs_time:8.4f} мс"
        )
