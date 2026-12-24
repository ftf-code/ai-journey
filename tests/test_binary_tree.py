import pytest

from algo.binary_tree import TreeNode, preorder, inorder, postorder


def make_tree() -> TreeNode:
    """      1
            / \\
           2   3
          / \\
         4   5
    """
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    return root


def test_preorder() -> None:
    assert preorder(make_tree()) == [1, 2, 4, 5, 3]


def test_inorder() -> None:
    assert inorder(make_tree()) == [4, 2, 5, 1, 3]


def test_postorder() -> None:
    assert postorder(make_tree()) == [4, 5, 2, 3, 1]


def test_empty_tree() -> None:
    assert preorder(None) == []
    assert inorder(None) == []
    assert postorder(None) == []