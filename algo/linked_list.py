class Node:
    """单链表节点。"""

    def __init__(self, value: int, next: "Node | None" = None) -> None:
        self.value = value
        self.next = next


class LinkedList:
    """单链表。"""

    def __init__(self) -> None:
        self.head: Node | None = None

    def append(self, value: int) -> None:
        """在尾部添加节点。"""
        new_node = Node(value)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

    def to_list(self) -> list[int]:
        """返回链表所有值组成的列表。"""
        result: list[int] = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def __len__(self) -> int:
        """返回节点个数。"""
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count

    def reverse(self) -> None:
        """原地反转链表。"""
        prev = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

