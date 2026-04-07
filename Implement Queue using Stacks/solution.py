"""Module"""
class Node:
    """node class"""
    def __init__(self, value, next_=None):
        self.value = value
        self.next = next_
class Stack:
    """stack implementation with linked list"""
    def __init__(self, top=None):
        self.top = top

    def push(self, item):
        """push"""
        old_top = self.top
        self.top = Node(item, old_top)

    def pop(self):
        """pop"""
        if self.top:
            old_top = self.top
            self.top = self.top.next
            return old_top.value
        return None

    def peek(self):
        """peek"""
        return self.top.value

    def is_empty(self):
        """is empty"""
        return self.top is None

class MyQueue:
    """class"""

    def __init__(self):
        self.s1 = Stack()
        self.s2 = Stack()


    def push(self, x: int) -> None:
        """push function"""
        self.s1.push(x)

    def pop(self) -> int:
        """pop function"""
        if self.s2.is_empty():
            while not self.s1.is_empty():
                self.s2.push(self.s1.pop())
        return self.s2.pop()

    def peek(self) -> int:
        """peek function"""
        if self.s2.is_empty():
            while not self.s1.is_empty():
                self.s2.push(self.s1.pop())
        return self.s2.peek()

    def empty(self) -> bool:
        """empty function"""
        return self.s1.is_empty() and self.s2.is_empty()
