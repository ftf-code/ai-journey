class TreeNode:
    """二叉树节点。"""

    def __init__(
        self,
        value: int,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ) -> None:
        self.value = value
        self.left = left
        self.right = right


def preorder(node: TreeNode | None) -> list[int]:
    """前序遍历：根 → 左 → 右。"""
    if not node:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def inorder(node: TreeNode | None) -> list[int]:
    """中序遍历：左 → 根 → 右。"""
    if not node:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def postorder(node: TreeNode | None) -> list[int]:
    """后序遍历：左 → 右 → 根。"""
    if not node:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]