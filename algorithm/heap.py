class MaxHeap:
    def __init__(self) -> None:
        self.heap = [None]
        self.size = 0

    def swap(self, a, b):
        self.heap[a], self.heap[b] = self.heap[b], self.heap[a]

    def insert(self, val):
        self.heap.append(val)
        self.size += 1
        if self.size == 0:
            return
        current = len(self.heap) - 1
        parent = current // 2
        while current > 1 and self.heap[parent] < self.heap[current]:
            self.swap(current, parent)
            current = parent
            parent = current // 2
        return

    def find_child(self, current):
        left, right = current * 2, current * 2 + 1
        if left > len(self.heap) - 1:
            return None
        elif right > len(self.heap) - 1:
            return left
        else:
            return left if self.heap[left] > self.heap[right] else right

    def remove(self):
        if self.size == 0:
            return None
        max_value = self.heap[0]
        self.swap(1, len(self.heap) - 1)
        self.heap.pop()
        self.size -= 1
        current = 1
        child = self.find_child(current)
        while child is not None and self.heap[current] and self.heap[child]:
            self.swap(current, child)
            current = child
            child = self.find_child(current)
        return max_value


# TODO: 아직 미완
class MinHeap:
    def __init__(self) -> None:
        self.heap = [None]
        self.size = 0

    def swap(self, a, b):
        self.heap[a], self.heap[b] = self.heap[b], self.heap[a]

    def insert(self, val):
        self.heap.append(val)
        self.size += 1
        if self.size == 0:
            return
        current = len(self.heap) - 1
        parent = current // 2
        while current > 1 and self.heap[parent] > self.heap[current]:
            self.swap(current, parent)
            current = parent
            parent = current // 2
        return

    def find_child(self, current):
        left, right = current * 2, current * 2 + 1
        if left > len(self.heap) - 1:
            return None
        elif right > len(self.heap) - 1:
            return left
        else:
            return left if self.heap[left] < self.heap[right] else right

    def remove(self):
        if self.size == 0:
            return None
        max_value = self.heap[0]
        self.swap(1, len(self.heap) - 1)
        self.heap.pop()
        self.size -= 1
        current = 1
        child = self.find_child(current)
        while child is not None and self.heap[current] and self.heap[child]:
            self.swap(current, child)
            current = child
            child = self.find_child(current)
        return max_value
