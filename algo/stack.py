class Stack:
    """后进先出（LIFO）栈。"""

    def __init__(self) -> None:
        self._items: list[int] = []

    def push(self, value: int) -> None:
        """入栈。"""
        self._items.append(value)

    def pop(self) -> int:
        """出栈并返回该值；空栈时抛 IndexError。"""
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> int:
        """查看栈顶但不弹出；空栈时抛 IndexError。"""
        if not self._items:
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def __len__(self) -> int:
        """返回元素个数。"""
        return len(self._items)