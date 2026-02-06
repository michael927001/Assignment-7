# emergency_queue.py

from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Patient:
    name: str
    urgency: int  # 1 (most urgent) to 10 (least urgent)

    def __post_init__(self) -> None:
        if not isinstance(self.urgency, int):
            raise TypeError("urgency must be an int")
        if self.urgency < 1 or self.urgency > 10:
            raise ValueError("urgency must be between 1 and 10 (inclusive)")


class MinHeap:
    """
    Custom min-heap where the smallest urgency value has highest priority.
    Index 0 is the root.
    """

    def __init__(self) -> None:
        self.data: List[Patient] = []

    def _parent(self, i: int) -> int:
        return (i - 1) // 2

    def _left(self, i: int) -> int:
        return (2 * i) + 1

    def _right(self, i: int) -> int:
        return (2 * i) + 2

    def heapify_up(self, index: int) -> None:
        while index > 0:
            parent_index = self._parent(index)
            if self.data[index].urgency < self.data[parent_index].urgency:
                self.data[index], self.data[parent_index] = self.data[parent_index], self.data[index]
                index = parent_index
            else:
                break

    def heapify_down(self, index: int) -> None:
        n = len(self.data)
        while True:
            left_i = self._left(index)
            right_i = self._right(index)
            smallest = index

            if left_i < n and self.data[left_i].urgency < self.data[smallest].urgency:
                smallest = left_i
            if right_i < n and self.data[right_i].urgency < self.data[smallest].urgency:
                smallest = right_i

            if smallest == index:
                break

            self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
            index = smallest

    def insert(self, patient: Patient) -> None:
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1)

    def print_heap(self) -> None:
        print("Current Queue:")
        for p in self.data:
            print(f"- {p.name} ({p.urgency})")

    def peek(self) -> Optional[Patient]:
        if not self.data:
            return None
        return self.data[0]

    def remove_min(self) -> Optional[Patient]:
        if not self.data:
            return None
        if len(self.data) == 1:
            return self.data.pop()

        min_patient = self.data[0]
        self.data[0] = self.data.pop()  # move last to root
        self.heapify_down(0)
        return min_patient


if __name__ == "__main__":
    heap = MinHeap()
    heap.insert(Patient("Jordan", 3))
    heap.insert(Patient("Taylor", 1))
    heap.insert(Patient("Avery", 5))
    heap.print_heap()

    next_up = heap.peek()
    if next_up:
        print(next_up.name, next_up.urgency)  # Taylor 1

    served = heap.remove_min()
    if served:
        print(served.name)  # Taylor

    heap.print_heap()

#DESIGN MEMO (Doctor Tree + Emergency Heap)
"""
A tree fits the doctor reporting structure because it is naturally hierarchical.
One doctor can supervise other doctors, and those doctors can supervise
others beneath them. In this project, I used a binary tree so that each
supervisor could have a left and right report. This made it easy to model
the organization and practice recursive logic while still keeping the
structure simple and readable.

The traversal order matters depending on what task is being performed.
Preorder traversal visits the supervisor first, which makes sense when
displaying leadership before their teams or walking the structure from
the top down. Inorder traversal does not sort the doctors in this case,
since the tree is not a search tree, but it still provides a consistent
left-to-right way to review the structure. Postorder traversal is useful
when information needs to be collected from all reports before processing
the supervisor, such as gathering updates before a summary.

A heap is well suited for emergency intake because patients must be seen
based on urgency, not arrival time. Using a min-heap ensures that the
patient with the lowest urgency number is always at the front of the
queue. After each patient is added or removed, the heapify operations
quickly restore order. This closely matches how a real emergency room
prioritizes patients in a fast-changing environment.
"""