"""
Day 2

Question/Problem Statement:
Write two methods in the DoublyLinkedList class:
1. A find method that searches for a value and returns its position or -1
   if not found.
2. A countOccurrences method that counts how many times a specified value
   appears in the list.

Program:
This program demonstrates searching for a value and counting its occurrences
in a doubly linked list.

Output:
Input List: 10 -> 20 -> 30 -> 20 -> 40 -> null
Find Position of 30: Position 2
Count Occurrences of 20: 2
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

    def find(self, value):
        current = self.head
        position = 0

        while current is not None:
            if current.data == value:
                return position
            current = current.next
            position += 1

        return -1

    def count_occurrences(self, value):
        count = 0
        current = self.head

        while current is not None:
            if current.data == value:
                count += 1
            current = current.next

        return count

    def to_string(self):
        values = []
        current = self.head

        while current is not None:
            values.append(str(current.data))
            current = current.next

        return " -> ".join(values) + " -> null"


if __name__ == "__main__":
    dll = DoublyLinkedList()
    for value in [10, 20, 30, 20, 40]:
        dll.append(value)

    print("Input List:", dll.to_string())

    position = dll.find(30)
    print(f"Find Position of 30: Position {position}")

    occurrences = dll.count_occurrences(20)
    print(f"Count Occurrences of 20: {occurrences}")