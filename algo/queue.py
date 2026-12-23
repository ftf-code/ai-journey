from collections import deque


class Queue:
    """先进先出（FIFO）队列。"""

    def __init__(self) -> None:
        self._items: deque[int] = deque()

    def enqueue(self, value: int) -> None:
        """入队。"""
        self._items.append(value)

    def dequeue(self) -> int:
        """出队并返回该值；空队列时抛 IndexError。"""
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def __len__(self) -> int:
        """返回元素个数。"""
        return len(self._items)