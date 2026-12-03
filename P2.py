class MaxHeapScheduler:
    def __init__(self):
        self.heap = []

    def insert(self, priority, name):
        self.heap.append((priority, name))
        self._sift_up(len(self.heap) - 1)

    def extract_max(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        top = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify(0)
        return top

    def _sift_up(self, i):
        parent = (i - 1) // 2
        while i > 0 and self.heap[i][0] > self.heap[parent][0]:
            self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
            i = parent
            parent = (i - 1) // 2

    def _heapify(self, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < len(self.heap) and self.heap[l][0] > self.heap[largest][0]:
            largest = l
        if r < len(self.heap) and self.heap[r][0] > self.heap[largest][0]:
            largest = r
        if largest != i:
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            self._heapify(largest)

scheduler = MaxHeapScheduler()
scheduler.insert(3, "Task A")
scheduler.insert(9, "Task B")
scheduler.insert(5, "Task C")
scheduler.insert(7, "Task D")

while scheduler.heap:
    priority, task = scheduler.extract_max()
    print(f"{task} (Priority: {priority})")
