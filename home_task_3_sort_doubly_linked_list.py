"""
Day 3

Question/Problem Statement:
Write a method to sort the doubly linked list in ascending order.
Implement a simple sorting algorithm like bubble sort or selection sort that
can handle node pointers. Sort the list by rearranging the next and prev
pointers instead of swapping data.

Program:
This program demonstrates pointer-based bubble sort on a doubly linked list.

Output:
Input List: 40 -> 20 -> 30 -> 10 -> null
Sorted List: 10 -> 20 -> 30 -> 40 -> null
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node
        new_node.prev = current

    def _swap_with_next(self, first):
        second = first.next
        if second is None:
            return

        previous_node = first.prev
        next_node = second.next

        if previous_node is not None:
            previous_node.next = second
        else:
            self.head = second

        second.prev = previous_node
        second.next = first
        first.prev = second
        first.next = next_node

        if next_node is not None:
            next_node.prev = first

    def sort(self):
        if self.head is None or self.head.next is None:
            return

        swapped = True
        while swapped:
            swapped = False
            current = self.head

            while current is not None and current.next is not None:
                if current.data > current.next.data:
                    self._swap_with_next(current)
                    swapped = True
                else:
                    current = current.next

    def to_string(self):
        values = []
        current = self.head

        while current is not None:
            values.append(str(current.data))
            current = current.next

        return " -> ".join(values) + " -> null"


if __name__ == "__main__":
    dll = DoublyLinkedList()
    for value in [40, 20, 30, 10]:
        dll.append(value)

    print("Input List:", dll.to_string())
    dll.sort()
    print("Sorted List:", dll.to_string())