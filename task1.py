
# -*- coding: utf-8 -*-

from __future__ import annotations
from typing import Optional

class Node:
    def __init__(self, key: int) -> None:
        self.key: int = key
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None

    def __repr__(self) -> str:
        return f"Node({self.key})"

def bst_insert(root: Optional[Node], key: int) -> Node:
    """Вставка в бінарне. Використовується для побудови прикладів."""
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = bst_insert(root.left, key)
    else:
        root.right = bst_insert(root.right, key)
    return root

def bst_min_value(root: Optional[Node]) -> Optional[int]:
    """
    Повертає найменше значення в бінарному/AVL.
    Ідея: рухаємося максимально ліворуч (мінімум завжди в лівій межі).
    Складність: O(h), де h — висота дерева.
    Якщо дерево порожнє — повертає None.
    """
    if root is None:
        return None
    cur = root
    while cur.left is not None:
        cur = cur.left
    return cur.key

if __name__ == "__main__":
    # Демонстрація
    values = [10, 5, 1, 7, 40, 50]
    root: Optional[Node] = None
    for v in values:
        root = bst_insert(root, v)
    print("Мінімальне значення:", bst_min_value(root))  # очікується 1
