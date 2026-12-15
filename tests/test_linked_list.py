from algo.linked_list import LinkedList


def test_append_and_to_list() -> None:
    """append 1,2,3 后 to_list 应为 [1, 2, 3]。"""
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    assert ll.to_list() == [1, 2, 3]


def test_empty_list() -> None:
    """空链表：to_list 为 []，len 为 0。"""
    ll = LinkedList()
    assert ll.to_list() == []
    assert len(ll) == 0


def test_reverse() -> None:
    """[1,2,3] 反转成 [3,2,1]；单节点反转后仍是 [1]。"""
    ll = LinkedList()
    for v in (1, 2, 3):
        ll.append(v)
    ll.reverse()
    assert ll.to_list() == [3, 2, 1]

    single = LinkedList()
    single.append(1)
    single.reverse()
    assert single.to_list() == [1]


def test_reverse_empty() -> None:
    """反转空链表不报错。"""
    ll = LinkedList()
    ll.reverse()
    assert ll.to_list() == []