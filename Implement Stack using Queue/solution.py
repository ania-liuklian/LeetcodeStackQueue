class Node:
    """class Node"""
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None
class Queue:
    """clas"""
    def __init__(self, top=None, end=None):
        self.top = top
        self.end = end

    def enqueue(self, item):
        """enqueue"""
        new_node = Node(item)
        if self.end is None:
            self.top = self.end = new_node
        else:
            new_node.prev = self.end
            self.end.next = new_node

            self.end = new_node

    def dequeue(self):
        """dequeue"""
        if self.top is None:
            return None

        old_top = self.top
        self.top = old_top.next

        if self.top is None:
            self.end = None
        else:
            self.top.prev = None

        return old_top.value

    def peek(self):
        """peek"""
        if self.top:
            return self.top.value
        return None

    def is_empty(self):
        """is empty"""
        return self.top is None and self.end is None

class MyStack:
    """class"""

    def __init__(self):
        self.q1 = Queue()
        self.q2 = Queue()


    def push(self, x: int) -> None:
        """push"""
        self.q2.enqueue(x)

        while not self.q1.is_empty():
            self.q2.enqueue(self.q1.dequeue())
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        """pop"""
        return self.q1.dequeue()
    def top(self) -> int:
        """top"""
        return self.q1.peek()
    def empty(self) -> bool:
        """"empty"""
        return self.q1.is_empty()
