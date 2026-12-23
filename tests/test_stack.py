import pytest

from algo.stack import Stack


def test_lifo() -> None:
    """后进先出：1,2,3 依次弹出 3,2,1。"""
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    assert len(s) == 3
    assert s.pop() == 3
    assert s.pop() == 2
    assert s.pop() == 1
    assert len(s) == 0


def test_empty_raises() -> None:
    """空栈 pop 和 peek 都要抛 IndexError。"""
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()