"""Module"""
from collections import defaultdict, deque
class FreqStack:
    """class"""

    def __init__(self):
        self.freq = defaultdict(int)
        self.group = defaultdict(deque)
        self.max_freq = 0

    def push(self, val):
        """push"""

        self.freq[val] += 1
        f = self.freq[val]
        self.group[f].append(val)
        self.max_freq = max(self.max_freq, f)

    def pop(self):
        """pop"""
        val = self.group[self.max_freq].pop()

        if not self.group[self.max_freq]:
            self.max_freq -= 1

        self.freq[val] -= 1
        return val
