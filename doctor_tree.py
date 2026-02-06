# doctor_tree.py

from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class DoctorNode:
    """A node in the doctor reporting tree."""
    name: str
    left: Optional["DoctorNode"] = None
    right: Optional["DoctorNode"] = None


class DoctorTree:
    """Manages the root of the doctor reporting tree."""

    def __init__(self) -> None:
        self.root: Optional[DoctorNode] = None

    def _find(self, node: Optional[DoctorNode], target_name: str) -> Optional[DoctorNode]:
        """Recursively find a doctor by name."""
        if node is None:
            return None
        if node.name == target_name:
            return node
        left_result = self._find(node.left, target_name)
        if left_result is not None:
            return left_result
        return self._find(node.right, target_name)

    def insert(self, parent_name: str, doctor_name: str, side: str) -> bool:
        """
        Insert doctor_name as a left or right report of parent_name.
        Returns True on success, False if parent not found or side invalid or spot occupied.
        """
        if self.root is None:
            return False

        side = side.lower().strip()
        if side not in ("left", "right"):
            return False

        parent = self._find(self.root, parent_name)
        if parent is None:
            return False

        new_node = DoctorNode(doctor_name)

        if side == "left":
            if parent.left is not None:
                return False
            parent.left = new_node
            return True

        # side == "right"
        if parent.right is not None:
            return False
        parent.right = new_node
        return True

    def preorder(self, node: Optional[DoctorNode]) -> List[str]:
        """Root, Left, Right"""
        if node is None:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node: Optional[DoctorNode]) -> List[str]:
        """Left, Root, Right"""
        if node is None:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)

    def postorder(self, node: Optional[DoctorNode]) -> List[str]:
        """Left, Right, Root"""
        if node is None:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]


if __name__ == "__main__":
    # Example usage / quick test
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")

    assert tree.insert("Dr. Croft", "Dr. Goldsmith", "right") is True
    assert tree.insert("Dr. Croft", "Dr. Phan", "left") is True
    assert tree.insert("Dr. Phan", "Dr. Carson", "right") is True
    assert tree.insert("Dr. Phan", "Dr. Morgan", "left") is True

    # Edge cases
    assert tree.insert("Dr. Nobody", "Dr. X", "left") is False   # parent doesn't exist
    assert tree.insert("Dr. Croft", "Dr. Y", "middle") is False  # invalid side
    assert tree.insert("Dr. Croft", "Dr. Z", "left") is False    # spot already taken

    print(tree.preorder(tree.root))   # ["Dr. Croft", "Dr. Phan", "Dr. Morgan", "Dr. Carson", "Dr. Goldsmith"]
    print(tree.inorder(tree.root))    # ["Dr. Morgan", "Dr. Phan", "Dr. Carson", "Dr. Croft", "Dr. Goldsmith"]
    print(tree.postorder(tree.root))  # ["Dr. Morgan", "Dr. Carson", "Dr. Phan", "Dr. Goldsmith", "Dr. Croft"]

