import pytest
from algo.queue import Queue

def test_fifo() -> None:
    """先进先出：1,2,3 依次出队 1,2,3。"""
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert len(q) == 3
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    assert q.dequeue() == 3
    assert len(q) == 0

def test_empty_raises() -> None:
    """空队列 dequeue 抛 IndexError"""
    q = Queue()
    with pytest.raises(IndexError):
        q.dequeue()