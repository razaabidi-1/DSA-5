"""
Day 1

Question/Problem Statement:
Write a method in the DoublyLinkedList class to insert a node at a given
position (0-based index). If the position is 0, insert at the beginning.
Otherwise, traverse the list to insert the node at the specified index.

Program:
This program demonstrates inserting a node at a specific position in a
doubly linked list.

Output:
Input List: 10 -> 20 -> 40 -> null
Insert 30 at position 2: 10 -> 20 -> 30 -> 40 -> null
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

    def insert_at_position(self, data, position):
        new_node = Node(data)

        if position <= 0 or self.head is None:
            new_node.next = self.head
            if self.head is not None:
                self.head.prev = new_node
            self.head = new_node
            return

        current = self.head
        current_index = 0

        while current.next is not None and current_index < position - 1:
            current = current.next
            current_index += 1

        new_node.next = current.next
        new_node.prev = current

        if current.next is not None:
            current.next.prev = new_node

        current.next = new_node

    def to_string(self):
        values = []
        current = self.head

        while current is not None:
            values.append(str(current.data))
            current = current.next

        return " -> ".join(values) + " -> null"


if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.append(10)
    dll.append(20)
    dll.append(40)

    print("Input List:", dll.to_string())
    dll.insert_at_position(30, 2)
    print("Insert 30 at position 2:", dll.to_string())